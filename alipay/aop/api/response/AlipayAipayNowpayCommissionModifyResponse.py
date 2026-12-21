#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse


class AlipayAipayNowpayCommissionModifyResponse(AlipayResponse):

    def __init__(self):
        super(AlipayAipayNowpayCommissionModifyResponse, self).__init__()
        self._commission_enabled = None
        self._operation_status = None
        self._sign_page_url = None

    @property
    def commission_enabled(self):
        return self._commission_enabled

    @commission_enabled.setter
    def commission_enabled(self, value):
        self._commission_enabled = value
    @property
    def operation_status(self):
        return self._operation_status

    @operation_status.setter
    def operation_status(self, value):
        self._operation_status = value
    @property
    def sign_page_url(self):
        return self._sign_page_url

    @sign_page_url.setter
    def sign_page_url(self, value):
        self._sign_page_url = value

    def parse_response_content(self, response_content):
        response = super(AlipayAipayNowpayCommissionModifyResponse, self).parse_response_content(response_content)
        if 'commission_enabled' in response:
            self.commission_enabled = response['commission_enabled']
        if 'operation_status' in response:
            self.operation_status = response['operation_status']
        if 'sign_page_url' in response:
            self.sign_page_url = response['sign_page_url']
