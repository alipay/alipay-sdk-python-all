#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse


class AlipayFinancialnetAuthFinancialinsthitQueryResponse(AlipayResponse):

    def __init__(self):
        super(AlipayFinancialnetAuthFinancialinsthitQueryResponse, self).__init__()
        self._hit_financial_inst = None
        self._inst_type = None

    @property
    def hit_financial_inst(self):
        return self._hit_financial_inst

    @hit_financial_inst.setter
    def hit_financial_inst(self, value):
        self._hit_financial_inst = value
    @property
    def inst_type(self):
        return self._inst_type

    @inst_type.setter
    def inst_type(self, value):
        self._inst_type = value

    def parse_response_content(self, response_content):
        response = super(AlipayFinancialnetAuthFinancialinsthitQueryResponse, self).parse_response_content(response_content)
        if 'hit_financial_inst' in response:
            self.hit_financial_inst = response['hit_financial_inst']
        if 'inst_type' in response:
            self.inst_type = response['inst_type']
