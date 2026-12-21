# -*- coding: utf-8 -*-
'''
Created on 2017-12-20

@author: liuqun
'''
import base64
import json
import warnings

import rsa

from alipay.aop.api.AlipayClientConfig import validate_sign_type
from alipay.aop.api.util.StringUtils import *


_UNSPECIFIED = object()
_HASH_METHODS = {'RSA2': 'SHA-256', 'RSA': 'SHA-1'}


def get_sign_content(all_params):
    sign_content = ""
    for (k, v) in sorted(all_params.items()):
        value = v
        if not isinstance(value, str):
            value = json.dumps(value, ensure_ascii=False)
        sign_content += ("&" + k + "=" + value)
    sign_content = sign_content[1:]
    return sign_content


def fill_private_key_marker(private_key):
    return add_start_end(private_key, "-----BEGIN RSA PRIVATE KEY-----\n", "\n-----END RSA PRIVATE KEY-----")


def fill_public_key_marker(public_key):
    return add_start_end(public_key, "-----BEGIN PUBLIC KEY-----\n", "\n-----END PUBLIC KEY-----")


def _message_bytes(message, charset):
    if isinstance(message, bytes):
        return message
    if isinstance(message, str):
        return message.encode(charset)
    raise TypeError('message must be str or bytes')


def _sign(private_key, sign_content, charset, sign_type):
    key = rsa.PrivateKey.load_pkcs1(fill_private_key_marker(private_key), format='PEM')
    signature = rsa.sign(_message_bytes(sign_content, charset), key, _HASH_METHODS[sign_type])
    return base64.b64encode(signature).decode('ascii')


def sign_with_rsa(private_key, sign_content, charset):
    return _sign(private_key, sign_content, charset, 'RSA')


def sign_with_rsa2(private_key, sign_content, charset):
    return _sign(private_key, sign_content, charset, 'RSA2')


def verify_with_rsa(public_key, message, sign, sign_type=_UNSPECIFIED, charset='utf-8'):
    """按本地 sign_type 验签。旧三参数调用仅保留兼容，仍由 rsa 识别摘要算法。"""
    if sign_type is _UNSPECIFIED:
        warnings.warn("Pass sign_type from local configuration to verify_with_rsa "
                      "(normally 'RSA2'); automatic detection is deprecated.",
                      DeprecationWarning, stacklevel=2)
    else:
        validate_sign_type(sign_type)
    key = rsa.PublicKey.load_pkcs1_openssl_pem(fill_public_key_marker(public_key))
    signature = base64.b64decode(sign, validate=sign_type is not _UNSPECIFIED)
    actual = rsa.verify(_message_bytes(message, charset), signature, key)
    if sign_type is _UNSPECIFIED:
        return bool(actual)
    return actual == _HASH_METHODS[sign_type]

