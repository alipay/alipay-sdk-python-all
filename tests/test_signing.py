# -*- coding: utf-8 -*-
import base64
import unittest
from unittest.mock import patch
from urllib.parse import parse_qsl

import rsa
from Crypto.PublicKey import RSA

from alipay.aop.api.AlipayClientConfig import AlipayClientConfig
from alipay.aop.api.DefaultAlipayClient import DefaultAlipayClient
from alipay.aop.api.exception.Exception import ResponseException
from alipay.aop.api.request.AlipayTradeQueryRequest import AlipayTradeQueryRequest
from alipay.aop.api.util.SignatureUtils import verify_with_rsa


BODY = '{"msg":"中文测试"}'
CLIENT = 'alipay.aop.api.DefaultAlipayClient.'


class SigningTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        key = RSA.generate(2048)
        cls.public = key.public_key().export_key().decode('ascii')
        cls.private = key.export_key(pkcs=1).decode('ascii')
        cls.other_public = RSA.generate(2048).public_key().export_key().decode('ascii')
        cls.signer = rsa.PrivateKey.load_pkcs1(cls.private)

    def setUp(self):
        self.config = AlipayClientConfig()
        self.config.app_id = 'test'
        self.config.app_private_key = self.private
        self.config.alipay_public_key = self.public
        self.client = DefaultAlipayClient(self.config)

    def sign(self, message, method='SHA-256'):
        raw = rsa.sign(message, self.signer, method)
        return base64.b64encode(raw).decode('ascii')

    def response(self, method='SHA-256', body=BODY):
        signature = self.sign(body.encode(self.config.charset), method)
        return ('{"test_response":%s,"sign":"%s"}' % (body, signature)).encode(self.config.charset)

    def execute(self, response):
        with patch(CLIENT + 'do_post', return_value=response):
            return self.client.execute(AlipayTradeQueryRequest())

    def test_default_request_is_rsa2(self):
        self.assertEqual('RSA2', self.config.sign_type)
        self.check_request('SHA-256')

    def test_explicit_legacy_request(self):
        self.config.sign_type = 'RSA'
        self.check_request('SHA-1')

    def check_request(self, method):
        request = AlipayTradeQueryRequest()
        request.add_other_text_param('subject', '中文')
        request.add_other_text_param('sign_type', 'ignored')
        params = dict(parse_qsl(self.client.sdk_execute(request)))
        self.assertEqual(self.config.sign_type, params['sign_type'])
        signature = base64.b64decode(params.pop('sign'))
        content = '&'.join('%s=%s' % item for item in sorted(params.items()))
        key = rsa.PublicKey.load_pkcs1_openssl_pem(self.public)
        self.assertEqual(method, rsa.verify(content.encode('utf-8'), signature, key))

    def test_explicit_empty_or_unknown_configuration(self):
        for invalid in ('', None, ' ', 'other', 'rsa2'):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                self.config.sign_type = invalid
        self.assertEqual('RSA2', self.config.sign_type)

    def test_invalid_custom_config_stops_before_transport(self):
        self.config._sign_type = 'unknown'
        with patch(CLIENT + 'do_post') as transport, self.assertRaises(ValueError):
            self.client.execute(AlipayTradeQueryRequest())
        transport.assert_not_called()

    def test_rsa2_response(self):
        self.assertEqual(BODY, self.execute(self.response()))
        with self.assertRaises(ResponseException):
            self.execute(self.response('SHA-1'))

    def test_legacy_response(self):
        self.config.sign_type = 'RSA'
        self.assertEqual(BODY, self.execute(self.response('SHA-1')))
        with self.assertRaises(ResponseException):
            self.execute(self.response())

    def test_other_hash_is_not_accepted(self):
        with self.assertRaises(ResponseException):
            self.execute(self.response('SHA-512'))

    def test_response_changes_and_invalid_signature(self):
        response = self.response()
        for bad in (response.replace(b'msg', b'new'), response.replace(b'"sign":"', b'"sign":"!'),
                    b'{"test_response":{},"sign":""}', b'{"test_response":{}}'):
            with self.assertRaises(ResponseException):
                self.execute(bad)

    def test_wrong_public_key(self):
        self.config.alipay_public_key = self.other_public
        with self.assertRaises(ResponseException):
            self.execute(self.response())

    def test_verify_before_decryption(self):
        self.config.encrypt_type = 'AES'
        self.config.encrypt_key = 'test'
        with patch(CLIENT + 'decrypt_content', return_value=BODY) as decrypt:
            with self.assertRaises(ResponseException):
                self.execute(self.response('SHA-1', '"ciphertext"'))
            decrypt.assert_not_called()
            self.assertEqual(BODY, self.execute(self.response(body='"ciphertext"')))
            decrypt.assert_called_once_with('ciphertext', 'AES', 'test', 'utf-8')

    def test_explicit_public_helper(self):
        for algorithm, method in (('RSA2', 'SHA-256'), ('RSA', 'SHA-1')):
            signature = self.sign(BODY.encode(), method)
            for expected in ('RSA2', 'RSA'):
                self.assertEqual(algorithm == expected,
                                 verify_with_rsa(self.public, BODY, signature, expected))

    def test_legacy_helper_warns_and_keeps_automatic_detection(self):
        for method in ('SHA-1', 'SHA-256'):
            signature = self.sign(BODY.encode(), method)
            with self.assertWarnsRegex(DeprecationWarning, 'sign_type'):
                self.assertTrue(verify_with_rsa(self.public, BODY.encode(), signature))

    def test_invalid_explicit_algorithm_is_not_legacy(self):
        signature = self.sign(BODY.encode())
        for invalid in ('', None, 'UNKNOWN'):
            with self.assertRaises(ValueError):
                verify_with_rsa(self.public, BODY, signature, invalid)

    def test_chinese_response_and_helper_use_configured_charset(self):
        self.config.charset = 'gbk'
        self.assertEqual(BODY, self.execute(self.response()))
        signature = self.sign(BODY.encode('gbk'))
        self.assertTrue(verify_with_rsa(self.public, BODY, signature, 'RSA2', charset='gbk'))

    def test_bytes_are_not_transcoded(self):
        message = b'\xff\x00\x80'
        self.assertTrue(verify_with_rsa(self.public, message, self.sign(message), 'RSA2'))

    def test_invalid_encoding_stops_processing(self):
        signature = self.sign(BODY.encode())
        with self.assertRaises(UnicodeEncodeError):
            verify_with_rsa(self.public, BODY, signature, 'RSA2', charset='ascii')
        with self.assertRaises(LookupError):
            verify_with_rsa(self.public, BODY, signature, 'RSA2', charset='unknown-charset')
        with self.assertRaises(UnicodeDecodeError):
            self.execute(b'\xff')

    def test_existing_unsigned_mode(self):
        self.config.skip_sign = True
        self.assertEqual(BODY, self.execute(('{"test_response":%s}' % BODY).encode()))
