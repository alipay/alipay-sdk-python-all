#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *
from alipay.aop.api.domain.AISaasReportEventPayload import AISaasReportEventPayload


class AlipayTradeEventAisaasSyncModel(object):

    def __init__(self):
        self._event_id = None
        self._event_payload = None
        self._event_type = None
        self._occurred_at = None

    @property
    def event_id(self):
        return self._event_id

    @event_id.setter
    def event_id(self, value):
        self._event_id = value
    @property
    def event_payload(self):
        return self._event_payload

    @event_payload.setter
    def event_payload(self, value):
        if isinstance(value, AISaasReportEventPayload):
            self._event_payload = value
        else:
            self._event_payload = AISaasReportEventPayload.from_alipay_dict(value)
    @property
    def event_type(self):
        return self._event_type

    @event_type.setter
    def event_type(self, value):
        self._event_type = value
    @property
    def occurred_at(self):
        return self._occurred_at

    @occurred_at.setter
    def occurred_at(self, value):
        self._occurred_at = value


    def to_alipay_dict(self):
        params = dict()
        if self.event_id:
            if hasattr(self.event_id, 'to_alipay_dict'):
                params['event_id'] = self.event_id.to_alipay_dict()
            else:
                params['event_id'] = self.event_id
        if self.event_payload:
            if hasattr(self.event_payload, 'to_alipay_dict'):
                params['event_payload'] = self.event_payload.to_alipay_dict()
            else:
                params['event_payload'] = self.event_payload
        if self.event_type:
            if hasattr(self.event_type, 'to_alipay_dict'):
                params['event_type'] = self.event_type.to_alipay_dict()
            else:
                params['event_type'] = self.event_type
        if self.occurred_at:
            if hasattr(self.occurred_at, 'to_alipay_dict'):
                params['occurred_at'] = self.occurred_at.to_alipay_dict()
            else:
                params['occurred_at'] = self.occurred_at
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AlipayTradeEventAisaasSyncModel()
        if 'event_id' in d:
            o.event_id = d['event_id']
        if 'event_payload' in d:
            o.event_payload = d['event_payload']
        if 'event_type' in d:
            o.event_type = d['event_type']
        if 'occurred_at' in d:
            o.occurred_at = d['occurred_at']
        return o


