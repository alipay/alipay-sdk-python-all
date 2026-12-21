#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse


class AlipayOfflineMarketingGapcateringThresholdTriggerResponse(AlipayResponse):

    def __init__(self):
        super(AlipayOfflineMarketingGapcateringThresholdTriggerResponse, self).__init__()
        self._amount = None
        self._threshold_amount = None
        self._voucher_id = None

    @property
    def amount(self):
        return self._amount

    @amount.setter
    def amount(self, value):
        self._amount = value
    @property
    def threshold_amount(self):
        return self._threshold_amount

    @threshold_amount.setter
    def threshold_amount(self, value):
        self._threshold_amount = value
    @property
    def voucher_id(self):
        return self._voucher_id

    @voucher_id.setter
    def voucher_id(self, value):
        self._voucher_id = value

    def parse_response_content(self, response_content):
        response = super(AlipayOfflineMarketingGapcateringThresholdTriggerResponse, self).parse_response_content(response_content)
        if 'amount' in response:
            self.amount = response['amount']
        if 'threshold_amount' in response:
            self.threshold_amount = response['threshold_amount']
        if 'voucher_id' in response:
            self.voucher_id = response['voucher_id']
