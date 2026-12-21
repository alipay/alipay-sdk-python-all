#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class CareeropenbasePrecisionLeadQuotaDetail(object):

    def __init__(self):
        self._available = None
        self._end_time = None
        self._merchant_order_no = None
        self._quota_no = None
        self._quota_status = None
        self._start_time = None
        self._total = None
        self._used = None

    @property
    def available(self):
        return self._available

    @available.setter
    def available(self, value):
        self._available = value
    @property
    def end_time(self):
        return self._end_time

    @end_time.setter
    def end_time(self, value):
        self._end_time = value
    @property
    def merchant_order_no(self):
        return self._merchant_order_no

    @merchant_order_no.setter
    def merchant_order_no(self, value):
        self._merchant_order_no = value
    @property
    def quota_no(self):
        return self._quota_no

    @quota_no.setter
    def quota_no(self, value):
        self._quota_no = value
    @property
    def quota_status(self):
        return self._quota_status

    @quota_status.setter
    def quota_status(self, value):
        self._quota_status = value
    @property
    def start_time(self):
        return self._start_time

    @start_time.setter
    def start_time(self, value):
        self._start_time = value
    @property
    def total(self):
        return self._total

    @total.setter
    def total(self, value):
        self._total = value
    @property
    def used(self):
        return self._used

    @used.setter
    def used(self, value):
        self._used = value


    def to_alipay_dict(self):
        params = dict()
        if self.available:
            if hasattr(self.available, 'to_alipay_dict'):
                params['available'] = self.available.to_alipay_dict()
            else:
                params['available'] = self.available
        if self.end_time:
            if hasattr(self.end_time, 'to_alipay_dict'):
                params['end_time'] = self.end_time.to_alipay_dict()
            else:
                params['end_time'] = self.end_time
        if self.merchant_order_no:
            if hasattr(self.merchant_order_no, 'to_alipay_dict'):
                params['merchant_order_no'] = self.merchant_order_no.to_alipay_dict()
            else:
                params['merchant_order_no'] = self.merchant_order_no
        if self.quota_no:
            if hasattr(self.quota_no, 'to_alipay_dict'):
                params['quota_no'] = self.quota_no.to_alipay_dict()
            else:
                params['quota_no'] = self.quota_no
        if self.quota_status:
            if hasattr(self.quota_status, 'to_alipay_dict'):
                params['quota_status'] = self.quota_status.to_alipay_dict()
            else:
                params['quota_status'] = self.quota_status
        if self.start_time:
            if hasattr(self.start_time, 'to_alipay_dict'):
                params['start_time'] = self.start_time.to_alipay_dict()
            else:
                params['start_time'] = self.start_time
        if self.total:
            if hasattr(self.total, 'to_alipay_dict'):
                params['total'] = self.total.to_alipay_dict()
            else:
                params['total'] = self.total
        if self.used:
            if hasattr(self.used, 'to_alipay_dict'):
                params['used'] = self.used.to_alipay_dict()
            else:
                params['used'] = self.used
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = CareeropenbasePrecisionLeadQuotaDetail()
        if 'available' in d:
            o.available = d['available']
        if 'end_time' in d:
            o.end_time = d['end_time']
        if 'merchant_order_no' in d:
            o.merchant_order_no = d['merchant_order_no']
        if 'quota_no' in d:
            o.quota_no = d['quota_no']
        if 'quota_status' in d:
            o.quota_status = d['quota_status']
        if 'start_time' in d:
            o.start_time = d['start_time']
        if 'total' in d:
            o.total = d['total']
        if 'used' in d:
            o.used = d['used']
        return o


