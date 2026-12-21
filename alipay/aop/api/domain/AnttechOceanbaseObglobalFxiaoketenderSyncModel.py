#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *
from alipay.aop.api.domain.FxiaokeTenderEvent import FxiaokeTenderEvent


class AnttechOceanbaseObglobalFxiaoketenderSyncModel(object):

    def __init__(self):
        self._tender_event = None

    @property
    def tender_event(self):
        return self._tender_event

    @tender_event.setter
    def tender_event(self, value):
        if isinstance(value, FxiaokeTenderEvent):
            self._tender_event = value
        else:
            self._tender_event = FxiaokeTenderEvent.from_alipay_dict(value)


    def to_alipay_dict(self):
        params = dict()
        if self.tender_event:
            if hasattr(self.tender_event, 'to_alipay_dict'):
                params['tender_event'] = self.tender_event.to_alipay_dict()
            else:
                params['tender_event'] = self.tender_event
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AnttechOceanbaseObglobalFxiaoketenderSyncModel()
        if 'tender_event' in d:
            o.tender_event = d['tender_event']
        return o


