#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse
from alipay.aop.api.domain.CertBillDetail import CertBillDetail


class AlipayOpenMiniBillDailyQueryResponse(AlipayResponse):

    def __init__(self):
        super(AlipayOpenMiniBillDailyQueryResponse, self).__init__()
        self._page_num = None
        self._page_size = None
        self._response = None
        self._total = None

    @property
    def page_num(self):
        return self._page_num

    @page_num.setter
    def page_num(self, value):
        self._page_num = value
    @property
    def page_size(self):
        return self._page_size

    @page_size.setter
    def page_size(self, value):
        self._page_size = value
    @property
    def response(self):
        return self._response

    @response.setter
    def response(self, value):
        if isinstance(value, list):
            self._response = list()
            for i in value:
                if isinstance(i, CertBillDetail):
                    self._response.append(i)
                else:
                    self._response.append(CertBillDetail.from_alipay_dict(i))
    @property
    def total(self):
        return self._total

    @total.setter
    def total(self, value):
        self._total = value

    def parse_response_content(self, response_content):
        response = super(AlipayOpenMiniBillDailyQueryResponse, self).parse_response_content(response_content)
        if 'page_num' in response:
            self.page_num = response['page_num']
        if 'page_size' in response:
            self.page_size = response['page_size']
        if 'response' in response:
            self.response = response['response']
        if 'total' in response:
            self.total = response['total']
