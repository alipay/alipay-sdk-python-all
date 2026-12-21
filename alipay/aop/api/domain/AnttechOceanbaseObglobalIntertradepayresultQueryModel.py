#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class AnttechOceanbaseObglobalIntertradepayresultQueryModel(object):

    def __init__(self):
        self._event_key = None
        self._event_type = None

    @property
    def event_key(self):
        return self._event_key

    @event_key.setter
    def event_key(self, value):
        self._event_key = value
    @property
    def event_type(self):
        return self._event_type

    @event_type.setter
    def event_type(self, value):
        self._event_type = value


    def to_alipay_dict(self):
        params = dict()
        if self.event_key:
            if hasattr(self.event_key, 'to_alipay_dict'):
                params['event_key'] = self.event_key.to_alipay_dict()
            else:
                params['event_key'] = self.event_key
        if self.event_type:
            if hasattr(self.event_type, 'to_alipay_dict'):
                params['event_type'] = self.event_type.to_alipay_dict()
            else:
                params['event_type'] = self.event_type
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AnttechOceanbaseObglobalIntertradepayresultQueryModel()
        if 'event_key' in d:
            o.event_key = d['event_key']
        if 'event_type' in d:
            o.event_type = d['event_type']
        return o


