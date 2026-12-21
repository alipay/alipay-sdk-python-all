#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse
from alipay.aop.api.domain.ExchangeInfo import ExchangeInfo


class AlipayCommerceExchangeBindQueryResponse(AlipayResponse):

    def __init__(self):
        super(AlipayCommerceExchangeBindQueryResponse, self).__init__()
        self._exchange_list = None

    @property
    def exchange_list(self):
        return self._exchange_list

    @exchange_list.setter
    def exchange_list(self, value):
        if isinstance(value, list):
            self._exchange_list = list()
            for i in value:
                if isinstance(i, ExchangeInfo):
                    self._exchange_list.append(i)
                else:
                    self._exchange_list.append(ExchangeInfo.from_alipay_dict(i))

    def parse_response_content(self, response_content):
        response = super(AlipayCommerceExchangeBindQueryResponse, self).parse_response_content(response_content)
        if 'exchange_list' in response:
            self.exchange_list = response['exchange_list']
