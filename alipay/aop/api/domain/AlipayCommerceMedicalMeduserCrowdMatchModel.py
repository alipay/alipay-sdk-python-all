#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class AlipayCommerceMedicalMeduserCrowdMatchModel(object):

    def __init__(self):
        self._account = None
        self._crowd_codes = None
        self._scene_code = None

    @property
    def account(self):
        return self._account

    @account.setter
    def account(self, value):
        self._account = value
    @property
    def crowd_codes(self):
        return self._crowd_codes

    @crowd_codes.setter
    def crowd_codes(self, value):
        if isinstance(value, list):
            self._crowd_codes = list()
            for i in value:
                self._crowd_codes.append(i)
    @property
    def scene_code(self):
        return self._scene_code

    @scene_code.setter
    def scene_code(self, value):
        self._scene_code = value


    def to_alipay_dict(self):
        params = dict()
        if self.account:
            if hasattr(self.account, 'to_alipay_dict'):
                params['account'] = self.account.to_alipay_dict()
            else:
                params['account'] = self.account
        if self.crowd_codes:
            if isinstance(self.crowd_codes, list):
                for i in range(0, len(self.crowd_codes)):
                    element = self.crowd_codes[i]
                    if hasattr(element, 'to_alipay_dict'):
                        self.crowd_codes[i] = element.to_alipay_dict()
            if hasattr(self.crowd_codes, 'to_alipay_dict'):
                params['crowd_codes'] = self.crowd_codes.to_alipay_dict()
            else:
                params['crowd_codes'] = self.crowd_codes
        if self.scene_code:
            if hasattr(self.scene_code, 'to_alipay_dict'):
                params['scene_code'] = self.scene_code.to_alipay_dict()
            else:
                params['scene_code'] = self.scene_code
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AlipayCommerceMedicalMeduserCrowdMatchModel()
        if 'account' in d:
            o.account = d['account']
        if 'crowd_codes' in d:
            o.crowd_codes = d['crowd_codes']
        if 'scene_code' in d:
            o.scene_code = d['scene_code']
        return o


