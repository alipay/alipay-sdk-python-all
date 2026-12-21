#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse


class AlipayOfflineMarketingGapcateringThresholdConsultResponse(AlipayResponse):

    def __init__(self):
        super(AlipayOfflineMarketingGapcateringThresholdConsultResponse, self).__init__()
        self._amount = None
        self._send_order_id = None

    @property
    def amount(self):
        return self._amount

    @amount.setter
    def amount(self, value):
        self._amount = value
    @property
    def send_order_id(self):
        return self._send_order_id

    @send_order_id.setter
    def send_order_id(self, value):
        self._send_order_id = value

    def parse_response_content(self, response_content):
        response = super(AlipayOfflineMarketingGapcateringThresholdConsultResponse, self).parse_response_content(response_content)
        if 'amount' in response:
            self.amount = response['amount']
        if 'send_order_id' in response:
            self.send_order_id = response['send_order_id']
