#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class PointStorePointValidity(object):

    def __init__(self):
        self._date = None
        self._days = None
        self._mode = None

    @property
    def date(self):
        return self._date

    @date.setter
    def date(self, value):
        self._date = value
    @property
    def days(self):
        return self._days

    @days.setter
    def days(self, value):
        self._days = value
    @property
    def mode(self):
        return self._mode

    @mode.setter
    def mode(self, value):
        self._mode = value


    def to_alipay_dict(self):
        params = dict()
        if self.date:
            if hasattr(self.date, 'to_alipay_dict'):
                params['date'] = self.date.to_alipay_dict()
            else:
                params['date'] = self.date
        if self.days:
            if hasattr(self.days, 'to_alipay_dict'):
                params['days'] = self.days.to_alipay_dict()
            else:
                params['days'] = self.days
        if self.mode:
            if hasattr(self.mode, 'to_alipay_dict'):
                params['mode'] = self.mode.to_alipay_dict()
            else:
                params['mode'] = self.mode
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = PointStorePointValidity()
        if 'date' in d:
            o.date = d['date']
        if 'days' in d:
            o.days = d['days']
        if 'mode' in d:
            o.mode = d['mode']
        return o


