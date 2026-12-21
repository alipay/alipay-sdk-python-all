#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse


class AlipayCommerceEcPaycodeUrlsharecodeGenerateResponse(AlipayResponse):

    def __init__(self):
        super(AlipayCommerceEcPaycodeUrlsharecodeGenerateResponse, self).__init__()
        self._pay_code_url = None
        self._share_code = None

    @property
    def pay_code_url(self):
        return self._pay_code_url

    @pay_code_url.setter
    def pay_code_url(self, value):
        self._pay_code_url = value
    @property
    def share_code(self):
        return self._share_code

    @share_code.setter
    def share_code(self, value):
        self._share_code = value

    def parse_response_content(self, response_content):
        response = super(AlipayCommerceEcPaycodeUrlsharecodeGenerateResponse, self).parse_response_content(response_content)
        if 'pay_code_url' in response:
            self.pay_code_url = response['pay_code_url']
        if 'share_code' in response:
            self.share_code = response['share_code']
