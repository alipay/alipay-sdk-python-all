#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class AIRetailCameraTokenTplink(object):

    def __init__(self):
        self._ak = None
        self._expire_time = None
        self._sk = None

    @property
    def ak(self):
        return self._ak

    @ak.setter
    def ak(self, value):
        self._ak = value
    @property
    def expire_time(self):
        return self._expire_time

    @expire_time.setter
    def expire_time(self, value):
        self._expire_time = value
    @property
    def sk(self):
        return self._sk

    @sk.setter
    def sk(self, value):
        self._sk = value


    def to_alipay_dict(self):
        params = dict()
        if self.ak:
            if hasattr(self.ak, 'to_alipay_dict'):
                params['ak'] = self.ak.to_alipay_dict()
            else:
                params['ak'] = self.ak
        if self.expire_time:
            if hasattr(self.expire_time, 'to_alipay_dict'):
                params['expire_time'] = self.expire_time.to_alipay_dict()
            else:
                params['expire_time'] = self.expire_time
        if self.sk:
            if hasattr(self.sk, 'to_alipay_dict'):
                params['sk'] = self.sk.to_alipay_dict()
            else:
                params['sk'] = self.sk
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AIRetailCameraTokenTplink()
        if 'ak' in d:
            o.ak = d['ak']
        if 'expire_time' in d:
            o.expire_time = d['expire_time']
        if 'sk' in d:
            o.sk = d['sk']
        return o


