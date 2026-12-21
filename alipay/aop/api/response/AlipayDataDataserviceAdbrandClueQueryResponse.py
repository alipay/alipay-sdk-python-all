#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse


class AlipayDataDataserviceAdbrandClueQueryResponse(AlipayResponse):

    def __init__(self):
        super(AlipayDataDataserviceAdbrandClueQueryResponse, self).__init__()
        self._cipher_data = None
        self._encrypt_key_id = None
        self._page_no = None
        self._page_size = None
        self._total = None

    @property
    def cipher_data(self):
        return self._cipher_data

    @cipher_data.setter
    def cipher_data(self, value):
        self._cipher_data = value
    @property
    def encrypt_key_id(self):
        return self._encrypt_key_id

    @encrypt_key_id.setter
    def encrypt_key_id(self, value):
        self._encrypt_key_id = value
    @property
    def page_no(self):
        return self._page_no

    @page_no.setter
    def page_no(self, value):
        self._page_no = value
    @property
    def page_size(self):
        return self._page_size

    @page_size.setter
    def page_size(self, value):
        self._page_size = value
    @property
    def total(self):
        return self._total

    @total.setter
    def total(self, value):
        self._total = value

    def parse_response_content(self, response_content):
        response = super(AlipayDataDataserviceAdbrandClueQueryResponse, self).parse_response_content(response_content)
        if 'cipher_data' in response:
            self.cipher_data = response['cipher_data']
        if 'encrypt_key_id' in response:
            self.encrypt_key_id = response['encrypt_key_id']
        if 'page_no' in response:
            self.page_no = response['page_no']
        if 'page_size' in response:
            self.page_size = response['page_size']
        if 'total' in response:
            self.total = response['total']
