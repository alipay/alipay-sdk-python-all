#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *
from alipay.aop.api.domain.OperateObject import OperateObject


class AlipayTradeSubscriptionEnableApplyModel(object):

    def __init__(self):
        self._operate_object = None
        self._operate_type = None
        self._out_request_no = None
        self._time_expire = None
        self._timeout_express = None

    @property
    def operate_object(self):
        return self._operate_object

    @operate_object.setter
    def operate_object(self, value):
        if isinstance(value, OperateObject):
            self._operate_object = value
        else:
            self._operate_object = OperateObject.from_alipay_dict(value)
    @property
    def operate_type(self):
        return self._operate_type

    @operate_type.setter
    def operate_type(self, value):
        self._operate_type = value
    @property
    def out_request_no(self):
        return self._out_request_no

    @out_request_no.setter
    def out_request_no(self, value):
        self._out_request_no = value
    @property
    def time_expire(self):
        return self._time_expire

    @time_expire.setter
    def time_expire(self, value):
        self._time_expire = value
    @property
    def timeout_express(self):
        return self._timeout_express

    @timeout_express.setter
    def timeout_express(self, value):
        self._timeout_express = value


    def to_alipay_dict(self):
        params = dict()
        if self.operate_object:
            if hasattr(self.operate_object, 'to_alipay_dict'):
                params['operate_object'] = self.operate_object.to_alipay_dict()
            else:
                params['operate_object'] = self.operate_object
        if self.operate_type:
            if hasattr(self.operate_type, 'to_alipay_dict'):
                params['operate_type'] = self.operate_type.to_alipay_dict()
            else:
                params['operate_type'] = self.operate_type
        if self.out_request_no:
            if hasattr(self.out_request_no, 'to_alipay_dict'):
                params['out_request_no'] = self.out_request_no.to_alipay_dict()
            else:
                params['out_request_no'] = self.out_request_no
        if self.time_expire:
            if hasattr(self.time_expire, 'to_alipay_dict'):
                params['time_expire'] = self.time_expire.to_alipay_dict()
            else:
                params['time_expire'] = self.time_expire
        if self.timeout_express:
            if hasattr(self.timeout_express, 'to_alipay_dict'):
                params['timeout_express'] = self.timeout_express.to_alipay_dict()
            else:
                params['timeout_express'] = self.timeout_express
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AlipayTradeSubscriptionEnableApplyModel()
        if 'operate_object' in d:
            o.operate_object = d['operate_object']
        if 'operate_type' in d:
            o.operate_type = d['operate_type']
        if 'out_request_no' in d:
            o.out_request_no = d['out_request_no']
        if 'time_expire' in d:
            o.time_expire = d['time_expire']
        if 'timeout_express' in d:
            o.timeout_express = d['timeout_express']
        return o


