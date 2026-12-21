#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class HouseAveragePrice(object):

    def __init__(self):
        self._mom_rate = None
        self._price = None
        self._price_unit = None
        self._yoy_rate = None

    @property
    def mom_rate(self):
        return self._mom_rate

    @mom_rate.setter
    def mom_rate(self, value):
        self._mom_rate = value
    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        self._price = value
    @property
    def price_unit(self):
        return self._price_unit

    @price_unit.setter
    def price_unit(self, value):
        self._price_unit = value
    @property
    def yoy_rate(self):
        return self._yoy_rate

    @yoy_rate.setter
    def yoy_rate(self, value):
        self._yoy_rate = value


    def to_alipay_dict(self):
        params = dict()
        if self.mom_rate:
            if hasattr(self.mom_rate, 'to_alipay_dict'):
                params['mom_rate'] = self.mom_rate.to_alipay_dict()
            else:
                params['mom_rate'] = self.mom_rate
        if self.price:
            if hasattr(self.price, 'to_alipay_dict'):
                params['price'] = self.price.to_alipay_dict()
            else:
                params['price'] = self.price
        if self.price_unit:
            if hasattr(self.price_unit, 'to_alipay_dict'):
                params['price_unit'] = self.price_unit.to_alipay_dict()
            else:
                params['price_unit'] = self.price_unit
        if self.yoy_rate:
            if hasattr(self.yoy_rate, 'to_alipay_dict'):
                params['yoy_rate'] = self.yoy_rate.to_alipay_dict()
            else:
                params['yoy_rate'] = self.yoy_rate
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = HouseAveragePrice()
        if 'mom_rate' in d:
            o.mom_rate = d['mom_rate']
        if 'price' in d:
            o.price = d['price']
        if 'price_unit' in d:
            o.price_unit = d['price_unit']
        if 'yoy_rate' in d:
            o.yoy_rate = d['yoy_rate']
        return o


