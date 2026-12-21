#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class AlipayEbppEbppTransferShakecodeCreateModel(object):

    def __init__(self):
        self._bind_value = None
        self._ch_info = None
        self._isv_code = None
        self._query_value = None

    @property
    def bind_value(self):
        return self._bind_value

    @bind_value.setter
    def bind_value(self, value):
        self._bind_value = value
    @property
    def ch_info(self):
        return self._ch_info

    @ch_info.setter
    def ch_info(self, value):
        self._ch_info = value
    @property
    def isv_code(self):
        return self._isv_code

    @isv_code.setter
    def isv_code(self, value):
        self._isv_code = value
    @property
    def query_value(self):
        return self._query_value

    @query_value.setter
    def query_value(self, value):
        self._query_value = value


    def to_alipay_dict(self):
        params = dict()
        if self.bind_value:
            if hasattr(self.bind_value, 'to_alipay_dict'):
                params['bind_value'] = self.bind_value.to_alipay_dict()
            else:
                params['bind_value'] = self.bind_value
        if self.ch_info:
            if hasattr(self.ch_info, 'to_alipay_dict'):
                params['ch_info'] = self.ch_info.to_alipay_dict()
            else:
                params['ch_info'] = self.ch_info
        if self.isv_code:
            if hasattr(self.isv_code, 'to_alipay_dict'):
                params['isv_code'] = self.isv_code.to_alipay_dict()
            else:
                params['isv_code'] = self.isv_code
        if self.query_value:
            if hasattr(self.query_value, 'to_alipay_dict'):
                params['query_value'] = self.query_value.to_alipay_dict()
            else:
                params['query_value'] = self.query_value
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AlipayEbppEbppTransferShakecodeCreateModel()
        if 'bind_value' in d:
            o.bind_value = d['bind_value']
        if 'ch_info' in d:
            o.ch_info = d['ch_info']
        if 'isv_code' in d:
            o.isv_code = d['isv_code']
        if 'query_value' in d:
            o.query_value = d['query_value']
        return o


