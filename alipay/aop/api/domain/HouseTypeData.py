#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *
from alipay.aop.api.domain.HouseAveragePrice import HouseAveragePrice


class HouseTypeData(object):

    def __init__(self):
        self._house_area = None
        self._house_area_unit = None
        self._house_type_desc = None
        self._house_type_price = None

    @property
    def house_area(self):
        return self._house_area

    @house_area.setter
    def house_area(self, value):
        self._house_area = value
    @property
    def house_area_unit(self):
        return self._house_area_unit

    @house_area_unit.setter
    def house_area_unit(self, value):
        self._house_area_unit = value
    @property
    def house_type_desc(self):
        return self._house_type_desc

    @house_type_desc.setter
    def house_type_desc(self, value):
        self._house_type_desc = value
    @property
    def house_type_price(self):
        return self._house_type_price

    @house_type_price.setter
    def house_type_price(self, value):
        if isinstance(value, HouseAveragePrice):
            self._house_type_price = value
        else:
            self._house_type_price = HouseAveragePrice.from_alipay_dict(value)


    def to_alipay_dict(self):
        params = dict()
        if self.house_area:
            if hasattr(self.house_area, 'to_alipay_dict'):
                params['house_area'] = self.house_area.to_alipay_dict()
            else:
                params['house_area'] = self.house_area
        if self.house_area_unit:
            if hasattr(self.house_area_unit, 'to_alipay_dict'):
                params['house_area_unit'] = self.house_area_unit.to_alipay_dict()
            else:
                params['house_area_unit'] = self.house_area_unit
        if self.house_type_desc:
            if hasattr(self.house_type_desc, 'to_alipay_dict'):
                params['house_type_desc'] = self.house_type_desc.to_alipay_dict()
            else:
                params['house_type_desc'] = self.house_type_desc
        if self.house_type_price:
            if hasattr(self.house_type_price, 'to_alipay_dict'):
                params['house_type_price'] = self.house_type_price.to_alipay_dict()
            else:
                params['house_type_price'] = self.house_type_price
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = HouseTypeData()
        if 'house_area' in d:
            o.house_area = d['house_area']
        if 'house_area_unit' in d:
            o.house_area_unit = d['house_area_unit']
        if 'house_type_desc' in d:
            o.house_type_desc = d['house_type_desc']
        if 'house_type_price' in d:
            o.house_type_price = d['house_type_price']
        return o


