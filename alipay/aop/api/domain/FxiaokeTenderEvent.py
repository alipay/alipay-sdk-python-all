#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *
from alipay.aop.api.domain.FxiaokeTenderAttachment import FxiaokeTenderAttachment


class FxiaokeTenderEvent(object):

    def __init__(self):
        self._attachments = None
        self._created_at = None
        self._deadline_date = None
        self._event_id = None
        self._event_type = None
        self._has_bid_document = None
        self._lead_code = None
        self._occurred_at = None
        self._source_tenant_id = None
        self._source_version = None
        self._task_id = None
        self._task_no = None

    @property
    def attachments(self):
        return self._attachments

    @attachments.setter
    def attachments(self, value):
        if isinstance(value, list):
            self._attachments = list()
            for i in value:
                if isinstance(i, FxiaokeTenderAttachment):
                    self._attachments.append(i)
                else:
                    self._attachments.append(FxiaokeTenderAttachment.from_alipay_dict(i))
    @property
    def created_at(self):
        return self._created_at

    @created_at.setter
    def created_at(self, value):
        self._created_at = value
    @property
    def deadline_date(self):
        return self._deadline_date

    @deadline_date.setter
    def deadline_date(self, value):
        self._deadline_date = value
    @property
    def event_id(self):
        return self._event_id

    @event_id.setter
    def event_id(self, value):
        self._event_id = value
    @property
    def event_type(self):
        return self._event_type

    @event_type.setter
    def event_type(self, value):
        self._event_type = value
    @property
    def has_bid_document(self):
        return self._has_bid_document

    @has_bid_document.setter
    def has_bid_document(self, value):
        self._has_bid_document = value
    @property
    def lead_code(self):
        return self._lead_code

    @lead_code.setter
    def lead_code(self, value):
        self._lead_code = value
    @property
    def occurred_at(self):
        return self._occurred_at

    @occurred_at.setter
    def occurred_at(self, value):
        self._occurred_at = value
    @property
    def source_tenant_id(self):
        return self._source_tenant_id

    @source_tenant_id.setter
    def source_tenant_id(self, value):
        self._source_tenant_id = value
    @property
    def source_version(self):
        return self._source_version

    @source_version.setter
    def source_version(self, value):
        self._source_version = value
    @property
    def task_id(self):
        return self._task_id

    @task_id.setter
    def task_id(self, value):
        self._task_id = value
    @property
    def task_no(self):
        return self._task_no

    @task_no.setter
    def task_no(self, value):
        self._task_no = value


    def to_alipay_dict(self):
        params = dict()
        if self.attachments:
            if isinstance(self.attachments, list):
                for i in range(0, len(self.attachments)):
                    element = self.attachments[i]
                    if hasattr(element, 'to_alipay_dict'):
                        self.attachments[i] = element.to_alipay_dict()
            if hasattr(self.attachments, 'to_alipay_dict'):
                params['attachments'] = self.attachments.to_alipay_dict()
            else:
                params['attachments'] = self.attachments
        if self.created_at:
            if hasattr(self.created_at, 'to_alipay_dict'):
                params['created_at'] = self.created_at.to_alipay_dict()
            else:
                params['created_at'] = self.created_at
        if self.deadline_date:
            if hasattr(self.deadline_date, 'to_alipay_dict'):
                params['deadline_date'] = self.deadline_date.to_alipay_dict()
            else:
                params['deadline_date'] = self.deadline_date
        if self.event_id:
            if hasattr(self.event_id, 'to_alipay_dict'):
                params['event_id'] = self.event_id.to_alipay_dict()
            else:
                params['event_id'] = self.event_id
        if self.event_type:
            if hasattr(self.event_type, 'to_alipay_dict'):
                params['event_type'] = self.event_type.to_alipay_dict()
            else:
                params['event_type'] = self.event_type
        if self.has_bid_document:
            if hasattr(self.has_bid_document, 'to_alipay_dict'):
                params['has_bid_document'] = self.has_bid_document.to_alipay_dict()
            else:
                params['has_bid_document'] = self.has_bid_document
        if self.lead_code:
            if hasattr(self.lead_code, 'to_alipay_dict'):
                params['lead_code'] = self.lead_code.to_alipay_dict()
            else:
                params['lead_code'] = self.lead_code
        if self.occurred_at:
            if hasattr(self.occurred_at, 'to_alipay_dict'):
                params['occurred_at'] = self.occurred_at.to_alipay_dict()
            else:
                params['occurred_at'] = self.occurred_at
        if self.source_tenant_id:
            if hasattr(self.source_tenant_id, 'to_alipay_dict'):
                params['source_tenant_id'] = self.source_tenant_id.to_alipay_dict()
            else:
                params['source_tenant_id'] = self.source_tenant_id
        if self.source_version:
            if hasattr(self.source_version, 'to_alipay_dict'):
                params['source_version'] = self.source_version.to_alipay_dict()
            else:
                params['source_version'] = self.source_version
        if self.task_id:
            if hasattr(self.task_id, 'to_alipay_dict'):
                params['task_id'] = self.task_id.to_alipay_dict()
            else:
                params['task_id'] = self.task_id
        if self.task_no:
            if hasattr(self.task_no, 'to_alipay_dict'):
                params['task_no'] = self.task_no.to_alipay_dict()
            else:
                params['task_no'] = self.task_no
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = FxiaokeTenderEvent()
        if 'attachments' in d:
            o.attachments = d['attachments']
        if 'created_at' in d:
            o.created_at = d['created_at']
        if 'deadline_date' in d:
            o.deadline_date = d['deadline_date']
        if 'event_id' in d:
            o.event_id = d['event_id']
        if 'event_type' in d:
            o.event_type = d['event_type']
        if 'has_bid_document' in d:
            o.has_bid_document = d['has_bid_document']
        if 'lead_code' in d:
            o.lead_code = d['lead_code']
        if 'occurred_at' in d:
            o.occurred_at = d['occurred_at']
        if 'source_tenant_id' in d:
            o.source_tenant_id = d['source_tenant_id']
        if 'source_version' in d:
            o.source_version = d['source_version']
        if 'task_id' in d:
            o.task_id = d['task_id']
        if 'task_no' in d:
            o.task_no = d['task_no']
        return o


