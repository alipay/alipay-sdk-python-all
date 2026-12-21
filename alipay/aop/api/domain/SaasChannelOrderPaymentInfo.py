#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class SaasChannelOrderPaymentInfo(object):

    def __init__(self):
        self._buyer_pay_amount = None
        self._receipt_amount = None
        self._send_pay_date = None

    @property
    def buyer_pay_amount(self):
        return self._buyer_pay_amount

    @buyer_pay_amount.setter
    def buyer_pay_amount(self, value):
        self._buyer_pay_amount = value
    @property
    def receipt_amount(self):
        return self._receipt_amount

    @receipt_amount.setter
    def receipt_amount(self, value):
        self._receipt_amount = value
    @property
    def send_pay_date(self):
        return self._send_pay_date

    @send_pay_date.setter
    def send_pay_date(self, value):
        self._send_pay_date = value


    def to_alipay_dict(self):
        params = dict()
        if self.buyer_pay_amount:
            if hasattr(self.buyer_pay_amount, 'to_alipay_dict'):
                params['buyer_pay_amount'] = self.buyer_pay_amount.to_alipay_dict()
            else:
                params['buyer_pay_amount'] = self.buyer_pay_amount
        if self.receipt_amount:
            if hasattr(self.receipt_amount, 'to_alipay_dict'):
                params['receipt_amount'] = self.receipt_amount.to_alipay_dict()
            else:
                params['receipt_amount'] = self.receipt_amount
        if self.send_pay_date:
            if hasattr(self.send_pay_date, 'to_alipay_dict'):
                params['send_pay_date'] = self.send_pay_date.to_alipay_dict()
            else:
                params['send_pay_date'] = self.send_pay_date
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = SaasChannelOrderPaymentInfo()
        if 'buyer_pay_amount' in d:
            o.buyer_pay_amount = d['buyer_pay_amount']
        if 'receipt_amount' in d:
            o.receipt_amount = d['receipt_amount']
        if 'send_pay_date' in d:
            o.send_pay_date = d['send_pay_date']
        return o


