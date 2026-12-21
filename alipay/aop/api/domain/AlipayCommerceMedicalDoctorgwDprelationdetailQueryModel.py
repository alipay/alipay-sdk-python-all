#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class AlipayCommerceMedicalDoctorgwDprelationdetailQueryModel(object):

    def __init__(self):
        self._base_flow_id = None
        self._business_code = None
        self._channel_code = None
        self._execution_flow_id = None
        self._owner_id = None
        self._patient_case_id = None
        self._role = None
        self._terminal_code = None
        self._terminal_version = None

    @property
    def base_flow_id(self):
        return self._base_flow_id

    @base_flow_id.setter
    def base_flow_id(self, value):
        self._base_flow_id = value
    @property
    def business_code(self):
        return self._business_code

    @business_code.setter
    def business_code(self, value):
        self._business_code = value
    @property
    def channel_code(self):
        return self._channel_code

    @channel_code.setter
    def channel_code(self, value):
        self._channel_code = value
    @property
    def execution_flow_id(self):
        return self._execution_flow_id

    @execution_flow_id.setter
    def execution_flow_id(self, value):
        self._execution_flow_id = value
    @property
    def owner_id(self):
        return self._owner_id

    @owner_id.setter
    def owner_id(self, value):
        self._owner_id = value
    @property
    def patient_case_id(self):
        return self._patient_case_id

    @patient_case_id.setter
    def patient_case_id(self, value):
        self._patient_case_id = value
    @property
    def role(self):
        return self._role

    @role.setter
    def role(self, value):
        self._role = value
    @property
    def terminal_code(self):
        return self._terminal_code

    @terminal_code.setter
    def terminal_code(self, value):
        self._terminal_code = value
    @property
    def terminal_version(self):
        return self._terminal_version

    @terminal_version.setter
    def terminal_version(self, value):
        self._terminal_version = value


    def to_alipay_dict(self):
        params = dict()
        if self.base_flow_id:
            if hasattr(self.base_flow_id, 'to_alipay_dict'):
                params['base_flow_id'] = self.base_flow_id.to_alipay_dict()
            else:
                params['base_flow_id'] = self.base_flow_id
        if self.business_code:
            if hasattr(self.business_code, 'to_alipay_dict'):
                params['business_code'] = self.business_code.to_alipay_dict()
            else:
                params['business_code'] = self.business_code
        if self.channel_code:
            if hasattr(self.channel_code, 'to_alipay_dict'):
                params['channel_code'] = self.channel_code.to_alipay_dict()
            else:
                params['channel_code'] = self.channel_code
        if self.execution_flow_id:
            if hasattr(self.execution_flow_id, 'to_alipay_dict'):
                params['execution_flow_id'] = self.execution_flow_id.to_alipay_dict()
            else:
                params['execution_flow_id'] = self.execution_flow_id
        if self.owner_id:
            if hasattr(self.owner_id, 'to_alipay_dict'):
                params['owner_id'] = self.owner_id.to_alipay_dict()
            else:
                params['owner_id'] = self.owner_id
        if self.patient_case_id:
            if hasattr(self.patient_case_id, 'to_alipay_dict'):
                params['patient_case_id'] = self.patient_case_id.to_alipay_dict()
            else:
                params['patient_case_id'] = self.patient_case_id
        if self.role:
            if hasattr(self.role, 'to_alipay_dict'):
                params['role'] = self.role.to_alipay_dict()
            else:
                params['role'] = self.role
        if self.terminal_code:
            if hasattr(self.terminal_code, 'to_alipay_dict'):
                params['terminal_code'] = self.terminal_code.to_alipay_dict()
            else:
                params['terminal_code'] = self.terminal_code
        if self.terminal_version:
            if hasattr(self.terminal_version, 'to_alipay_dict'):
                params['terminal_version'] = self.terminal_version.to_alipay_dict()
            else:
                params['terminal_version'] = self.terminal_version
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AlipayCommerceMedicalDoctorgwDprelationdetailQueryModel()
        if 'base_flow_id' in d:
            o.base_flow_id = d['base_flow_id']
        if 'business_code' in d:
            o.business_code = d['business_code']
        if 'channel_code' in d:
            o.channel_code = d['channel_code']
        if 'execution_flow_id' in d:
            o.execution_flow_id = d['execution_flow_id']
        if 'owner_id' in d:
            o.owner_id = d['owner_id']
        if 'patient_case_id' in d:
            o.patient_case_id = d['patient_case_id']
        if 'role' in d:
            o.role = d['role']
        if 'terminal_code' in d:
            o.terminal_code = d['terminal_code']
        if 'terminal_version' in d:
            o.terminal_version = d['terminal_version']
        return o


