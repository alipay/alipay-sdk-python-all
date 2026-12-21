#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class SaasChannelOrderRefundInfo(object):

    def __init__(self):
        self._channel_refund_no = None
        self._gmt_refund_pay = None
        self._refund_amount = None
        self._refund_no = None
        self._refund_source = None
        self._refund_status = None

    @property
    def channel_refund_no(self):
        return self._channel_refund_no

    @channel_refund_no.setter
    def channel_refund_no(self, value):
        self._channel_refund_no = value
    @property
    def gmt_refund_pay(self):
        return self._gmt_refund_pay

    @gmt_refund_pay.setter
    def gmt_refund_pay(self, value):
        self._gmt_refund_pay = value
    @property
    def refund_amount(self):
        return self._refund_amount

    @refund_amount.setter
    def refund_amount(self, value):
        self._refund_amount = value
    @property
    def refund_no(self):
        return self._refund_no

    @refund_no.setter
    def refund_no(self, value):
        self._refund_no = value
    @property
    def refund_source(self):
        return self._refund_source

    @refund_source.setter
    def refund_source(self, value):
        self._refund_source = value
    @property
    def refund_status(self):
        return self._refund_status

    @refund_status.setter
    def refund_status(self, value):
        self._refund_status = value


    def to_alipay_dict(self):
        params = dict()
        if self.channel_refund_no:
            if hasattr(self.channel_refund_no, 'to_alipay_dict'):
                params['channel_refund_no'] = self.channel_refund_no.to_alipay_dict()
            else:
                params['channel_refund_no'] = self.channel_refund_no
        if self.gmt_refund_pay:
            if hasattr(self.gmt_refund_pay, 'to_alipay_dict'):
                params['gmt_refund_pay'] = self.gmt_refund_pay.to_alipay_dict()
            else:
                params['gmt_refund_pay'] = self.gmt_refund_pay
        if self.refund_amount:
            if hasattr(self.refund_amount, 'to_alipay_dict'):
                params['refund_amount'] = self.refund_amount.to_alipay_dict()
            else:
                params['refund_amount'] = self.refund_amount
        if self.refund_no:
            if hasattr(self.refund_no, 'to_alipay_dict'):
                params['refund_no'] = self.refund_no.to_alipay_dict()
            else:
                params['refund_no'] = self.refund_no
        if self.refund_source:
            if hasattr(self.refund_source, 'to_alipay_dict'):
                params['refund_source'] = self.refund_source.to_alipay_dict()
            else:
                params['refund_source'] = self.refund_source
        if self.refund_status:
            if hasattr(self.refund_status, 'to_alipay_dict'):
                params['refund_status'] = self.refund_status.to_alipay_dict()
            else:
                params['refund_status'] = self.refund_status
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = SaasChannelOrderRefundInfo()
        if 'channel_refund_no' in d:
            o.channel_refund_no = d['channel_refund_no']
        if 'gmt_refund_pay' in d:
            o.gmt_refund_pay = d['gmt_refund_pay']
        if 'refund_amount' in d:
            o.refund_amount = d['refund_amount']
        if 'refund_no' in d:
            o.refund_no = d['refund_no']
        if 'refund_source' in d:
            o.refund_source = d['refund_source']
        if 'refund_status' in d:
            o.refund_status = d['refund_status']
        return o


