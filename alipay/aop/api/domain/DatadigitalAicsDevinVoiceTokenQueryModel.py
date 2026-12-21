#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class DatadigitalAicsDevinVoiceTokenQueryModel(object):

    def __init__(self):
        self._robot_code = None
        self._tenant_id = None

    @property
    def robot_code(self):
        return self._robot_code

    @robot_code.setter
    def robot_code(self, value):
        self._robot_code = value
    @property
    def tenant_id(self):
        return self._tenant_id

    @tenant_id.setter
    def tenant_id(self, value):
        self._tenant_id = value


    def to_alipay_dict(self):
        params = dict()
        if self.robot_code:
            if hasattr(self.robot_code, 'to_alipay_dict'):
                params['robot_code'] = self.robot_code.to_alipay_dict()
            else:
                params['robot_code'] = self.robot_code
        if self.tenant_id:
            if hasattr(self.tenant_id, 'to_alipay_dict'):
                params['tenant_id'] = self.tenant_id.to_alipay_dict()
            else:
                params['tenant_id'] = self.tenant_id
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = DatadigitalAicsDevinVoiceTokenQueryModel()
        if 'robot_code' in d:
            o.robot_code = d['robot_code']
        if 'tenant_id' in d:
            o.tenant_id = d['tenant_id']
        return o


