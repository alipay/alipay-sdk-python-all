#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class AlipayCommerceLogisticsExpressmanWalletrangeSetModel(object):

    def __init__(self):
        self._brand_code = None
        self._high_threshold = None
        self._low_threshold = None
        self._station_id = None

    @property
    def brand_code(self):
        return self._brand_code

    @brand_code.setter
    def brand_code(self, value):
        self._brand_code = value
    @property
    def high_threshold(self):
        return self._high_threshold

    @high_threshold.setter
    def high_threshold(self, value):
        self._high_threshold = value
    @property
    def low_threshold(self):
        return self._low_threshold

    @low_threshold.setter
    def low_threshold(self, value):
        self._low_threshold = value
    @property
    def station_id(self):
        return self._station_id

    @station_id.setter
    def station_id(self, value):
        self._station_id = value


    def to_alipay_dict(self):
        params = dict()
        if self.brand_code:
            if hasattr(self.brand_code, 'to_alipay_dict'):
                params['brand_code'] = self.brand_code.to_alipay_dict()
            else:
                params['brand_code'] = self.brand_code
        if self.high_threshold:
            if hasattr(self.high_threshold, 'to_alipay_dict'):
                params['high_threshold'] = self.high_threshold.to_alipay_dict()
            else:
                params['high_threshold'] = self.high_threshold
        if self.low_threshold:
            if hasattr(self.low_threshold, 'to_alipay_dict'):
                params['low_threshold'] = self.low_threshold.to_alipay_dict()
            else:
                params['low_threshold'] = self.low_threshold
        if self.station_id:
            if hasattr(self.station_id, 'to_alipay_dict'):
                params['station_id'] = self.station_id.to_alipay_dict()
            else:
                params['station_id'] = self.station_id
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AlipayCommerceLogisticsExpressmanWalletrangeSetModel()
        if 'brand_code' in d:
            o.brand_code = d['brand_code']
        if 'high_threshold' in d:
            o.high_threshold = d['high_threshold']
        if 'low_threshold' in d:
            o.low_threshold = d['low_threshold']
        if 'station_id' in d:
            o.station_id = d['station_id']
        return o


