#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class SaasChannelOrderCloseInfo(object):

    def __init__(self):
        self._close_reason = None
        self._close_time = None

    @property
    def close_reason(self):
        return self._close_reason

    @close_reason.setter
    def close_reason(self, value):
        self._close_reason = value
    @property
    def close_time(self):
        return self._close_time

    @close_time.setter
    def close_time(self, value):
        self._close_time = value


    def to_alipay_dict(self):
        params = dict()
        if self.close_reason:
            if hasattr(self.close_reason, 'to_alipay_dict'):
                params['close_reason'] = self.close_reason.to_alipay_dict()
            else:
                params['close_reason'] = self.close_reason
        if self.close_time:
            if hasattr(self.close_time, 'to_alipay_dict'):
                params['close_time'] = self.close_time.to_alipay_dict()
            else:
                params['close_time'] = self.close_time
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = SaasChannelOrderCloseInfo()
        if 'close_reason' in d:
            o.close_reason = d['close_reason']
        if 'close_time' in d:
            o.close_time = d['close_time']
        return o


