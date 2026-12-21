#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse


class ZhimaCreditPeEntrustOrderresultModifyResponse(AlipayResponse):

    def __init__(self):
        super(ZhimaCreditPeEntrustOrderresultModifyResponse, self).__init__()
        self._credit_biz_order_id = None
        self._result_type = None

    @property
    def credit_biz_order_id(self):
        return self._credit_biz_order_id

    @credit_biz_order_id.setter
    def credit_biz_order_id(self, value):
        self._credit_biz_order_id = value
    @property
    def result_type(self):
        return self._result_type

    @result_type.setter
    def result_type(self, value):
        self._result_type = value

    def parse_response_content(self, response_content):
        response = super(ZhimaCreditPeEntrustOrderresultModifyResponse, self).parse_response_content(response_content)
        if 'credit_biz_order_id' in response:
            self.credit_biz_order_id = response['credit_biz_order_id']
        if 'result_type' in response:
            self.result_type = response['result_type']
