#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class AnttechOceanbaseEnterpriseCorrectionModifyModel(object):

    def __init__(self):
        self._action = None
        self._entity_id = None
        self._module = None
        self._operator = None
        self._reason = None
        self._request_time = None
        self._selected_groups = None
        self._signature = None
        self._snapshot_token = None
        self._target = None

    @property
    def action(self):
        return self._action

    @action.setter
    def action(self, value):
        self._action = value
    @property
    def entity_id(self):
        return self._entity_id

    @entity_id.setter
    def entity_id(self, value):
        self._entity_id = value
    @property
    def module(self):
        return self._module

    @module.setter
    def module(self, value):
        self._module = value
    @property
    def operator(self):
        return self._operator

    @operator.setter
    def operator(self, value):
        self._operator = value
    @property
    def reason(self):
        return self._reason

    @reason.setter
    def reason(self, value):
        self._reason = value
    @property
    def request_time(self):
        return self._request_time

    @request_time.setter
    def request_time(self, value):
        self._request_time = value
    @property
    def selected_groups(self):
        return self._selected_groups

    @selected_groups.setter
    def selected_groups(self, value):
        if isinstance(value, list):
            self._selected_groups = list()
            for i in value:
                self._selected_groups.append(i)
    @property
    def signature(self):
        return self._signature

    @signature.setter
    def signature(self, value):
        self._signature = value
    @property
    def snapshot_token(self):
        return self._snapshot_token

    @snapshot_token.setter
    def snapshot_token(self, value):
        self._snapshot_token = value
    @property
    def target(self):
        return self._target

    @target.setter
    def target(self, value):
        self._target = value


    def to_alipay_dict(self):
        params = dict()
        if self.action:
            if hasattr(self.action, 'to_alipay_dict'):
                params['action'] = self.action.to_alipay_dict()
            else:
                params['action'] = self.action
        if self.entity_id:
            if hasattr(self.entity_id, 'to_alipay_dict'):
                params['entity_id'] = self.entity_id.to_alipay_dict()
            else:
                params['entity_id'] = self.entity_id
        if self.module:
            if hasattr(self.module, 'to_alipay_dict'):
                params['module'] = self.module.to_alipay_dict()
            else:
                params['module'] = self.module
        if self.operator:
            if hasattr(self.operator, 'to_alipay_dict'):
                params['operator'] = self.operator.to_alipay_dict()
            else:
                params['operator'] = self.operator
        if self.reason:
            if hasattr(self.reason, 'to_alipay_dict'):
                params['reason'] = self.reason.to_alipay_dict()
            else:
                params['reason'] = self.reason
        if self.request_time:
            if hasattr(self.request_time, 'to_alipay_dict'):
                params['request_time'] = self.request_time.to_alipay_dict()
            else:
                params['request_time'] = self.request_time
        if self.selected_groups:
            if isinstance(self.selected_groups, list):
                for i in range(0, len(self.selected_groups)):
                    element = self.selected_groups[i]
                    if hasattr(element, 'to_alipay_dict'):
                        self.selected_groups[i] = element.to_alipay_dict()
            if hasattr(self.selected_groups, 'to_alipay_dict'):
                params['selected_groups'] = self.selected_groups.to_alipay_dict()
            else:
                params['selected_groups'] = self.selected_groups
        if self.signature:
            if hasattr(self.signature, 'to_alipay_dict'):
                params['signature'] = self.signature.to_alipay_dict()
            else:
                params['signature'] = self.signature
        if self.snapshot_token:
            if hasattr(self.snapshot_token, 'to_alipay_dict'):
                params['snapshot_token'] = self.snapshot_token.to_alipay_dict()
            else:
                params['snapshot_token'] = self.snapshot_token
        if self.target:
            if hasattr(self.target, 'to_alipay_dict'):
                params['target'] = self.target.to_alipay_dict()
            else:
                params['target'] = self.target
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AnttechOceanbaseEnterpriseCorrectionModifyModel()
        if 'action' in d:
            o.action = d['action']
        if 'entity_id' in d:
            o.entity_id = d['entity_id']
        if 'module' in d:
            o.module = d['module']
        if 'operator' in d:
            o.operator = d['operator']
        if 'reason' in d:
            o.reason = d['reason']
        if 'request_time' in d:
            o.request_time = d['request_time']
        if 'selected_groups' in d:
            o.selected_groups = d['selected_groups']
        if 'signature' in d:
            o.signature = d['signature']
        if 'snapshot_token' in d:
            o.snapshot_token = d['snapshot_token']
        if 'target' in d:
            o.target = d['target']
        return o


