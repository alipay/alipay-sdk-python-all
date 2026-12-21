#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse


class AlipayTradePreQueryResponse(AlipayResponse):

    def __init__(self):
        super(AlipayTradePreQueryResponse, self).__init__()
        self._buyer_cert_type = None
        self._buyer_pass_certify_time = None
        self._is_buyer_bind_domestic_bankcard = None
        self._is_buyer_bind_domestic_mobile = None
        self._seller_type = None

    @property
    def buyer_cert_type(self):
        return self._buyer_cert_type

    @buyer_cert_type.setter
    def buyer_cert_type(self, value):
        self._buyer_cert_type = value
    @property
    def buyer_pass_certify_time(self):
        return self._buyer_pass_certify_time

    @buyer_pass_certify_time.setter
    def buyer_pass_certify_time(self, value):
        self._buyer_pass_certify_time = value
    @property
    def is_buyer_bind_domestic_bankcard(self):
        return self._is_buyer_bind_domestic_bankcard

    @is_buyer_bind_domestic_bankcard.setter
    def is_buyer_bind_domestic_bankcard(self, value):
        self._is_buyer_bind_domestic_bankcard = value
    @property
    def is_buyer_bind_domestic_mobile(self):
        return self._is_buyer_bind_domestic_mobile

    @is_buyer_bind_domestic_mobile.setter
    def is_buyer_bind_domestic_mobile(self, value):
        self._is_buyer_bind_domestic_mobile = value
    @property
    def seller_type(self):
        return self._seller_type

    @seller_type.setter
    def seller_type(self, value):
        self._seller_type = value

    def parse_response_content(self, response_content):
        response = super(AlipayTradePreQueryResponse, self).parse_response_content(response_content)
        if 'buyer_cert_type' in response:
            self.buyer_cert_type = response['buyer_cert_type']
        if 'buyer_pass_certify_time' in response:
            self.buyer_pass_certify_time = response['buyer_pass_certify_time']
        if 'is_buyer_bind_domestic_bankcard' in response:
            self.is_buyer_bind_domestic_bankcard = response['is_buyer_bind_domestic_bankcard']
        if 'is_buyer_bind_domestic_mobile' in response:
            self.is_buyer_bind_domestic_mobile = response['is_buyer_bind_domestic_mobile']
        if 'seller_type' in response:
            self.seller_type = response['seller_type']
