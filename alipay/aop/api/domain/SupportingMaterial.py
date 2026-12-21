#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class SupportingMaterial(object):

    def __init__(self):
        self._gmt_start = None
        self._material_name = None
        self._material_required = None
        self._material_type = None
        self._rule_name = None

    @property
    def gmt_start(self):
        return self._gmt_start

    @gmt_start.setter
    def gmt_start(self, value):
        self._gmt_start = value
    @property
    def material_name(self):
        return self._material_name

    @material_name.setter
    def material_name(self, value):
        self._material_name = value
    @property
    def material_required(self):
        return self._material_required

    @material_required.setter
    def material_required(self, value):
        self._material_required = value
    @property
    def material_type(self):
        return self._material_type

    @material_type.setter
    def material_type(self, value):
        self._material_type = value
    @property
    def rule_name(self):
        return self._rule_name

    @rule_name.setter
    def rule_name(self, value):
        self._rule_name = value


    def to_alipay_dict(self):
        params = dict()
        if self.gmt_start:
            if hasattr(self.gmt_start, 'to_alipay_dict'):
                params['gmt_start'] = self.gmt_start.to_alipay_dict()
            else:
                params['gmt_start'] = self.gmt_start
        if self.material_name:
            if hasattr(self.material_name, 'to_alipay_dict'):
                params['material_name'] = self.material_name.to_alipay_dict()
            else:
                params['material_name'] = self.material_name
        if self.material_required:
            if hasattr(self.material_required, 'to_alipay_dict'):
                params['material_required'] = self.material_required.to_alipay_dict()
            else:
                params['material_required'] = self.material_required
        if self.material_type:
            if hasattr(self.material_type, 'to_alipay_dict'):
                params['material_type'] = self.material_type.to_alipay_dict()
            else:
                params['material_type'] = self.material_type
        if self.rule_name:
            if hasattr(self.rule_name, 'to_alipay_dict'):
                params['rule_name'] = self.rule_name.to_alipay_dict()
            else:
                params['rule_name'] = self.rule_name
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = SupportingMaterial()
        if 'gmt_start' in d:
            o.gmt_start = d['gmt_start']
        if 'material_name' in d:
            o.material_name = d['material_name']
        if 'material_required' in d:
            o.material_required = d['material_required']
        if 'material_type' in d:
            o.material_type = d['material_type']
        if 'rule_name' in d:
            o.rule_name = d['rule_name']
        return o


