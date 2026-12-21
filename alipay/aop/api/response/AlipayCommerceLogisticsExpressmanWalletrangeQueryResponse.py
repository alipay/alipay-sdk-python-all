#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse


class AlipayCommerceLogisticsExpressmanWalletrangeQueryResponse(AlipayResponse):

    def __init__(self):
        super(AlipayCommerceLogisticsExpressmanWalletrangeQueryResponse, self).__init__()
        self._range_level = None

    @property
    def range_level(self):
        return self._range_level

    @range_level.setter
    def range_level(self, value):
        self._range_level = value

    def parse_response_content(self, response_content):
        response = super(AlipayCommerceLogisticsExpressmanWalletrangeQueryResponse, self).parse_response_content(response_content)
        if 'range_level' in response:
            self.range_level = response['range_level']
