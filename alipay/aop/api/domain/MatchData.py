#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class MatchData(object):

    def __init__(self):
        self._inner_id = None
        self._original_id = None

    @property
    def inner_id(self):
        return self._inner_id

    @inner_id.setter
    def inner_id(self, value):
        self._inner_id = value
    @property
    def original_id(self):
        return self._original_id

    @original_id.setter
    def original_id(self, value):
        self._original_id = value


    def to_alipay_dict(self):
        params = dict()
        if self.inner_id:
            if hasattr(self.inner_id, 'to_alipay_dict'):
                params['inner_id'] = self.inner_id.to_alipay_dict()
            else:
                params['inner_id'] = self.inner_id
        if self.original_id:
            if hasattr(self.original_id, 'to_alipay_dict'):
                params['original_id'] = self.original_id.to_alipay_dict()
            else:
                params['original_id'] = self.original_id
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = MatchData()
        if 'inner_id' in d:
            o.inner_id = d['inner_id']
        if 'original_id' in d:
            o.original_id = d['original_id']
        return o


