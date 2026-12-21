#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class AssetEcoOrderIsvBackDetail(object):

    def __init__(self):
        self._eco_code = None
        self._effective_trade_status = None
        self._is_valid_order = None
        self._out_order_id = None
        self._update_date = None

    @property
    def eco_code(self):
        return self._eco_code

    @eco_code.setter
    def eco_code(self, value):
        self._eco_code = value
    @property
    def effective_trade_status(self):
        return self._effective_trade_status

    @effective_trade_status.setter
    def effective_trade_status(self, value):
        self._effective_trade_status = value
    @property
    def is_valid_order(self):
        return self._is_valid_order

    @is_valid_order.setter
    def is_valid_order(self, value):
        self._is_valid_order = value
    @property
    def out_order_id(self):
        return self._out_order_id

    @out_order_id.setter
    def out_order_id(self, value):
        self._out_order_id = value
    @property
    def update_date(self):
        return self._update_date

    @update_date.setter
    def update_date(self, value):
        self._update_date = value


    def to_alipay_dict(self):
        params = dict()
        if self.eco_code:
            if hasattr(self.eco_code, 'to_alipay_dict'):
                params['eco_code'] = self.eco_code.to_alipay_dict()
            else:
                params['eco_code'] = self.eco_code
        if self.effective_trade_status:
            if hasattr(self.effective_trade_status, 'to_alipay_dict'):
                params['effective_trade_status'] = self.effective_trade_status.to_alipay_dict()
            else:
                params['effective_trade_status'] = self.effective_trade_status
        if self.is_valid_order:
            if hasattr(self.is_valid_order, 'to_alipay_dict'):
                params['is_valid_order'] = self.is_valid_order.to_alipay_dict()
            else:
                params['is_valid_order'] = self.is_valid_order
        if self.out_order_id:
            if hasattr(self.out_order_id, 'to_alipay_dict'):
                params['out_order_id'] = self.out_order_id.to_alipay_dict()
            else:
                params['out_order_id'] = self.out_order_id
        if self.update_date:
            if hasattr(self.update_date, 'to_alipay_dict'):
                params['update_date'] = self.update_date.to_alipay_dict()
            else:
                params['update_date'] = self.update_date
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AssetEcoOrderIsvBackDetail()
        if 'eco_code' in d:
            o.eco_code = d['eco_code']
        if 'effective_trade_status' in d:
            o.effective_trade_status = d['effective_trade_status']
        if 'is_valid_order' in d:
            o.is_valid_order = d['is_valid_order']
        if 'out_order_id' in d:
            o.out_order_id = d['out_order_id']
        if 'update_date' in d:
            o.update_date = d['update_date']
        return o


