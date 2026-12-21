#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class AISaasReportEventPayload(object):

    def __init__(self):
        self._external_agreement_no = None
        self._out_trade_no = None
        self._product_id = None
        self._product_name = None
        self._subscription_id = None
        self._third_party_inst_order_no = None

    @property
    def external_agreement_no(self):
        return self._external_agreement_no

    @external_agreement_no.setter
    def external_agreement_no(self, value):
        self._external_agreement_no = value
    @property
    def out_trade_no(self):
        return self._out_trade_no

    @out_trade_no.setter
    def out_trade_no(self, value):
        self._out_trade_no = value
    @property
    def product_id(self):
        return self._product_id

    @product_id.setter
    def product_id(self, value):
        self._product_id = value
    @property
    def product_name(self):
        return self._product_name

    @product_name.setter
    def product_name(self, value):
        self._product_name = value
    @property
    def subscription_id(self):
        return self._subscription_id

    @subscription_id.setter
    def subscription_id(self, value):
        self._subscription_id = value
    @property
    def third_party_inst_order_no(self):
        return self._third_party_inst_order_no

    @third_party_inst_order_no.setter
    def third_party_inst_order_no(self, value):
        self._third_party_inst_order_no = value


    def to_alipay_dict(self):
        params = dict()
        if self.external_agreement_no:
            if hasattr(self.external_agreement_no, 'to_alipay_dict'):
                params['external_agreement_no'] = self.external_agreement_no.to_alipay_dict()
            else:
                params['external_agreement_no'] = self.external_agreement_no
        if self.out_trade_no:
            if hasattr(self.out_trade_no, 'to_alipay_dict'):
                params['out_trade_no'] = self.out_trade_no.to_alipay_dict()
            else:
                params['out_trade_no'] = self.out_trade_no
        if self.product_id:
            if hasattr(self.product_id, 'to_alipay_dict'):
                params['product_id'] = self.product_id.to_alipay_dict()
            else:
                params['product_id'] = self.product_id
        if self.product_name:
            if hasattr(self.product_name, 'to_alipay_dict'):
                params['product_name'] = self.product_name.to_alipay_dict()
            else:
                params['product_name'] = self.product_name
        if self.subscription_id:
            if hasattr(self.subscription_id, 'to_alipay_dict'):
                params['subscription_id'] = self.subscription_id.to_alipay_dict()
            else:
                params['subscription_id'] = self.subscription_id
        if self.third_party_inst_order_no:
            if hasattr(self.third_party_inst_order_no, 'to_alipay_dict'):
                params['third_party_inst_order_no'] = self.third_party_inst_order_no.to_alipay_dict()
            else:
                params['third_party_inst_order_no'] = self.third_party_inst_order_no
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AISaasReportEventPayload()
        if 'external_agreement_no' in d:
            o.external_agreement_no = d['external_agreement_no']
        if 'out_trade_no' in d:
            o.out_trade_no = d['out_trade_no']
        if 'product_id' in d:
            o.product_id = d['product_id']
        if 'product_name' in d:
            o.product_name = d['product_name']
        if 'subscription_id' in d:
            o.subscription_id = d['subscription_id']
        if 'third_party_inst_order_no' in d:
            o.third_party_inst_order_no = d['third_party_inst_order_no']
        return o


