#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class CrowdIdentityAuthModel(object):

    def __init__(self):
        self._auth_provider = None
        self._benefit_status = None
        self._identification_type = None

    @property
    def auth_provider(self):
        return self._auth_provider

    @auth_provider.setter
    def auth_provider(self, value):
        self._auth_provider = value
    @property
    def benefit_status(self):
        return self._benefit_status

    @benefit_status.setter
    def benefit_status(self, value):
        self._benefit_status = value
    @property
    def identification_type(self):
        return self._identification_type

    @identification_type.setter
    def identification_type(self, value):
        self._identification_type = value


    def to_alipay_dict(self):
        params = dict()
        if self.auth_provider:
            if hasattr(self.auth_provider, 'to_alipay_dict'):
                params['auth_provider'] = self.auth_provider.to_alipay_dict()
            else:
                params['auth_provider'] = self.auth_provider
        if self.benefit_status:
            if hasattr(self.benefit_status, 'to_alipay_dict'):
                params['benefit_status'] = self.benefit_status.to_alipay_dict()
            else:
                params['benefit_status'] = self.benefit_status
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
        o = CrowdIdentityAuthModel()
        if 'auth_provider' in d:
            o.auth_provider = d['auth_provider']
        if 'benefit_status' in d:
            o.benefit_status = d['benefit_status']
        if 'identification_type' in d:
            o.identification_type = d['identification_type']
        return o


