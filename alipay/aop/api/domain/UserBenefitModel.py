#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class UserBenefitModel(object):

    def __init__(self):
        self._effective_time = None
        self._expire_time = None
        self._identification_status = None
        self._identification_type = None

    @property
    def effective_time(self):
        return self._effective_time

    @effective_time.setter
    def effective_time(self, value):
        self._effective_time = value
    @property
    def expire_time(self):
        return self._expire_time

    @expire_time.setter
    def expire_time(self, value):
        self._expire_time = value
    @property
    def identification_status(self):
        return self._identification_status

    @identification_status.setter
    def identification_status(self, value):
        self._identification_status = value
    @property
    def identification_type(self):
        return self._identification_type

    @identification_type.setter
    def identification_type(self, value):
        self._identification_type = value


    def to_alipay_dict(self):
        params = dict()
        if self.effective_time:
            if hasattr(self.effective_time, 'to_alipay_dict'):
                params['effective_time'] = self.effective_time.to_alipay_dict()
            else:
                params['effective_time'] = self.effective_time
        if self.expire_time:
            if hasattr(self.expire_time, 'to_alipay_dict'):
                params['expire_time'] = self.expire_time.to_alipay_dict()
            else:
                params['expire_time'] = self.expire_time
        if self.identification_status:
            if hasattr(self.identification_status, 'to_alipay_dict'):
                params['identification_status'] = self.identification_status.to_alipay_dict()
            else:
                params['identification_status'] = self.identification_status
        if self.identification_type:
            if hasattr(self.identification_type, 'to_alipay_dict'):
                params['identification_type'] = self.identification_type.to_alipay_dict()
            else:
                params['identification_type'] = self.identification_type
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = UserBenefitModel()
        if 'effective_time' in d:
            o.effective_time = d['effective_time']
        if 'expire_time' in d:
            o.expire_time = d['expire_time']
        if 'identification_status' in d:
            o.identification_status = d['identification_status']
        if 'identification_type' in d:
            o.identification_type = d['identification_type']
        return o


