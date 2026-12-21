#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class FollowupStrategyJson(object):

    def __init__(self):
        self._caller_number = None

    @property
    def caller_number(self):
        return self._caller_number

    @caller_number.setter
    def caller_number(self, value):
        self._caller_number = value


    def to_alipay_dict(self):
        params = dict()
        if self.caller_number:
            if hasattr(self.caller_number, 'to_alipay_dict'):
                params['caller_number'] = self.caller_number.to_alipay_dict()
            else:
                params['caller_number'] = self.caller_number
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = FollowupStrategyJson()
        if 'caller_number' in d:
            o.caller_number = d['caller_number']
        return o


