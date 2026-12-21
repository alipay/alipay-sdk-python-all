#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class ExchangeInfo(object):

    def __init__(self):
        self._exchange_code = None
        self._exchange_status = None
        self._item_name = None
        self._order_id = None
        self._shop_id = None
        self._valid_end_time = None
        self._valid_start_time = None

    @property
    def exchange_code(self):
        return self._exchange_code

    @exchange_code.setter
    def exchange_code(self, value):
        self._exchange_code = value
    @property
    def exchange_status(self):
        return self._exchange_status

    @exchange_status.setter
    def exchange_status(self, value):
        self._exchange_status = value
    @property
    def item_name(self):
        return self._item_name

    @item_name.setter
    def item_name(self, value):
        self._item_name = value
    @property
    def order_id(self):
        return self._order_id

    @order_id.setter
    def order_id(self, value):
        self._order_id = value
    @property
    def shop_id(self):
        return self._shop_id

    @shop_id.setter
    def shop_id(self, value):
        self._shop_id = value
    @property
    def valid_end_time(self):
        return self._valid_end_time

    @valid_end_time.setter
    def valid_end_time(self, value):
        self._valid_end_time = value
    @property
    def valid_start_time(self):
        return self._valid_start_time

    @valid_start_time.setter
    def valid_start_time(self, value):
        self._valid_start_time = value


    def to_alipay_dict(self):
        params = dict()
        if self.exchange_code:
            if hasattr(self.exchange_code, 'to_alipay_dict'):
                params['exchange_code'] = self.exchange_code.to_alipay_dict()
            else:
                params['exchange_code'] = self.exchange_code
        if self.exchange_status:
            if hasattr(self.exchange_status, 'to_alipay_dict'):
                params['exchange_status'] = self.exchange_status.to_alipay_dict()
            else:
                params['exchange_status'] = self.exchange_status
        if self.item_name:
            if hasattr(self.item_name, 'to_alipay_dict'):
                params['item_name'] = self.item_name.to_alipay_dict()
            else:
                params['item_name'] = self.item_name
        if self.order_id:
            if hasattr(self.order_id, 'to_alipay_dict'):
                params['order_id'] = self.order_id.to_alipay_dict()
            else:
                params['order_id'] = self.order_id
        if self.shop_id:
            if hasattr(self.shop_id, 'to_alipay_dict'):
                params['shop_id'] = self.shop_id.to_alipay_dict()
            else:
                params['shop_id'] = self.shop_id
        if self.valid_end_time:
            if hasattr(self.valid_end_time, 'to_alipay_dict'):
                params['valid_end_time'] = self.valid_end_time.to_alipay_dict()
            else:
                params['valid_end_time'] = self.valid_end_time
        if self.valid_start_time:
            if hasattr(self.valid_start_time, 'to_alipay_dict'):
                params['valid_start_time'] = self.valid_start_time.to_alipay_dict()
            else:
                params['valid_start_time'] = self.valid_start_time
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = ExchangeInfo()
        if 'exchange_code' in d:
            o.exchange_code = d['exchange_code']
        if 'exchange_status' in d:
            o.exchange_status = d['exchange_status']
        if 'item_name' in d:
            o.item_name = d['item_name']
        if 'order_id' in d:
            o.order_id = d['order_id']
        if 'shop_id' in d:
            o.shop_id = d['shop_id']
        if 'valid_end_time' in d:
            o.valid_end_time = d['valid_end_time']
        if 'valid_start_time' in d:
            o.valid_start_time = d['valid_start_time']
        return o


