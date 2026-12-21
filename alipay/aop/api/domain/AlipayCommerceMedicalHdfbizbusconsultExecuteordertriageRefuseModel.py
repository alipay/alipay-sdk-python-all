#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class AlipayCommerceMedicalHdfbizbusconsultExecuteordertriageRefuseModel(object):

    def __init__(self):
        self._basic_intention_id = None
        self._comment = None
        self._execute_order_id = None
        self._inspector_id = None
        self._reason = None

    @property
    def basic_intention_id(self):
        return self._basic_intention_id

    @basic_intention_id.setter
    def basic_intention_id(self, value):
        self._basic_intention_id = value
    @property
    def comment(self):
        return self._comment

    @comment.setter
    def comment(self, value):
        self._comment = value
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
    def reason(self):
        return self._reason

    @reason.setter
    def reason(self, value):
        self._reason = value


    def to_alipay_dict(self):
        params = dict()
        if self.basic_intention_id:
            if hasattr(self.basic_intention_id, 'to_alipay_dict'):
                params['basic_intention_id'] = self.basic_intention_id.to_alipay_dict()
            else:
                params['basic_intention_id'] = self.basic_intention_id
        if self.comment:
            if hasattr(self.comment, 'to_alipay_dict'):
                params['comment'] = self.comment.to_alipay_dict()
            else:
                params['comment'] = self.comment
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
        if self.reason:
            if hasattr(self.reason, 'to_alipay_dict'):
                params['reason'] = self.reason.to_alipay_dict()
            else:
                params['reason'] = self.reason
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AlipayCommerceMedicalHdfbizbusconsultExecuteordertriageRefuseModel()
        if 'basic_intention_id' in d:
            o.basic_intention_id = d['basic_intention_id']
        if 'comment' in d:
            o.comment = d['comment']
        if 'execute_order_id' in d:
            o.execute_order_id = d['execute_order_id']
        if 'inspector_id' in d:
            o.inspector_id = d['inspector_id']
        if 'reason' in d:
            o.reason = d['reason']
        return o


