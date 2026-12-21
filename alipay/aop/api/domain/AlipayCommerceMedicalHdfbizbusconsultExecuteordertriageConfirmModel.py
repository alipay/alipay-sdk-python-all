#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class AlipayCommerceMedicalHdfbizbusconsultExecuteordertriageConfirmModel(object):

    def __init__(self):
        self._execute_order_id = None
        self._inspector_id = None
        self._inspector_name = None
        self._service_flow_type = None
        self._source_combination_id = None

    @property
    def execute_order_id(self):
        return self._execute_order_id

    @execute_order_id.setter
    def execute_order_id(self, value):
        self._execute_order_id = value
    @property
    def inspector_id(self):
        return self._inspector_id

    @inspector_id.setter
    def inspector_id(self, value):
        self._inspector_id = value
    @property
    def inspector_name(self):
        return self._inspector_name

    @inspector_name.setter
    def inspector_name(self, value):
        self._inspector_name = value
    @property
    def service_flow_type(self):
        return self._service_flow_type

    @service_flow_type.setter
    def service_flow_type(self, value):
        self._service_flow_type = value
    @property
    def source_combination_id(self):
        return self._source_combination_id

    @source_combination_id.setter
    def source_combination_id(self, value):
        self._source_combination_id = value


    def to_alipay_dict(self):
        params = dict()
        if self.execute_order_id:
            if hasattr(self.execute_order_id, 'to_alipay_dict'):
                params['execute_order_id'] = self.execute_order_id.to_alipay_dict()
            else:
                params['execute_order_id'] = self.execute_order_id
        if self.inspector_id:
            if hasattr(self.inspector_id, 'to_alipay_dict'):
                params['inspector_id'] = self.inspector_id.to_alipay_dict()
            else:
                params['inspector_id'] = self.inspector_id
        if self.inspector_name:
            if hasattr(self.inspector_name, 'to_alipay_dict'):
                params['inspector_name'] = self.inspector_name.to_alipay_dict()
            else:
                params['inspector_name'] = self.inspector_name
        if self.service_flow_type:
            if hasattr(self.service_flow_type, 'to_alipay_dict'):
                params['service_flow_type'] = self.service_flow_type.to_alipay_dict()
            else:
                params['service_flow_type'] = self.service_flow_type
        if self.source_combination_id:
            if hasattr(self.source_combination_id, 'to_alipay_dict'):
                params['source_combination_id'] = self.source_combination_id.to_alipay_dict()
            else:
                params['source_combination_id'] = self.source_combination_id
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AlipayCommerceMedicalHdfbizbusconsultExecuteordertriageConfirmModel()
        if 'execute_order_id' in d:
            o.execute_order_id = d['execute_order_id']
        if 'inspector_id' in d:
            o.inspector_id = d['inspector_id']
        if 'inspector_name' in d:
            o.inspector_name = d['inspector_name']
        if 'service_flow_type' in d:
            o.service_flow_type = d['service_flow_type']
        if 'source_combination_id' in d:
            o.source_combination_id = d['source_combination_id']
        return o


