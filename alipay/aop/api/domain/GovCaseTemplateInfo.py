#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class GovCaseTemplateInfo(object):

    def __init__(self):
        self._item_name = None
        self._note = None
        self._org_name = None
        self._status_desc = None
        self._target_page_url = None

    @property
    def item_name(self):
        return self._item_name

    @item_name.setter
    def item_name(self, value):
        self._item_name = value
    @property
    def note(self):
        return self._note

    @note.setter
    def note(self, value):
        self._note = value
    @property
    def org_name(self):
        return self._org_name

    @org_name.setter
    def org_name(self, value):
        self._org_name = value
    @property
    def status_desc(self):
        return self._status_desc

    @status_desc.setter
    def status_desc(self, value):
        self._status_desc = value
    @property
    def target_page_url(self):
        return self._target_page_url

    @target_page_url.setter
    def target_page_url(self, value):
        self._target_page_url = value


    def to_alipay_dict(self):
        params = dict()
        if self.item_name:
            if hasattr(self.item_name, 'to_alipay_dict'):
                params['item_name'] = self.item_name.to_alipay_dict()
            else:
                params['item_name'] = self.item_name
        if self.note:
            if hasattr(self.note, 'to_alipay_dict'):
                params['note'] = self.note.to_alipay_dict()
            else:
                params['note'] = self.note
        if self.org_name:
            if hasattr(self.org_name, 'to_alipay_dict'):
                params['org_name'] = self.org_name.to_alipay_dict()
            else:
                params['org_name'] = self.org_name
        if self.status_desc:
            if hasattr(self.status_desc, 'to_alipay_dict'):
                params['status_desc'] = self.status_desc.to_alipay_dict()
            else:
                params['status_desc'] = self.status_desc
        if self.target_page_url:
            if hasattr(self.target_page_url, 'to_alipay_dict'):
                params['target_page_url'] = self.target_page_url.to_alipay_dict()
            else:
                params['target_page_url'] = self.target_page_url
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = GovCaseTemplateInfo()
        if 'item_name' in d:
            o.item_name = d['item_name']
        if 'note' in d:
            o.note = d['note']
        if 'org_name' in d:
            o.org_name = d['org_name']
        if 'status_desc' in d:
            o.status_desc = d['status_desc']
        if 'target_page_url' in d:
            o.target_page_url = d['target_page_url']
        return o


