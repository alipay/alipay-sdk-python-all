#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class AlipayAipayNowpayCommissionModifyModel(object):

    def __init__(self):
        self._commission_enabled = None
        self._external_owner_id = None
        self._out_product_id = None

    @property
    def commission_enabled(self):
        return self._commission_enabled

    @commission_enabled.setter
    def commission_enabled(self, value):
        self._commission_enabled = value
    @property
    def external_owner_id(self):
        return self._external_owner_id

    @external_owner_id.setter
    def external_owner_id(self, value):
        self._external_owner_id = value
    @property
    def out_product_id(self):
        return self._out_product_id

    @out_product_id.setter
    def out_product_id(self, value):
        self._out_product_id = value


    def to_alipay_dict(self):
        params = dict()
        if self.commission_enabled:
            if hasattr(self.commission_enabled, 'to_alipay_dict'):
                params['commission_enabled'] = self.commission_enabled.to_alipay_dict()
            else:
                params['commission_enabled'] = self.commission_enabled
        if self.external_owner_id:
            if hasattr(self.external_owner_id, 'to_alipay_dict'):
                params['external_owner_id'] = self.external_owner_id.to_alipay_dict()
            else:
                params['external_owner_id'] = self.external_owner_id
        if self.out_product_id:
            if hasattr(self.out_product_id, 'to_alipay_dict'):
                params['out_product_id'] = self.out_product_id.to_alipay_dict()
            else:
                params['out_product_id'] = self.out_product_id
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AlipayAipayNowpayCommissionModifyModel()
        if 'commission_enabled' in d:
            o.commission_enabled = d['commission_enabled']
        if 'external_owner_id' in d:
            o.external_owner_id = d['external_owner_id']
        if 'out_product_id' in d:
            o.out_product_id = d['out_product_id']
        return o


