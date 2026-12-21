#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class AlipayCommerceCareerOpenbaseBrandrecruitmentQueryModel(object):

    def __init__(self):
        self._apply_id = None
        self._apply_time_end = None
        self._apply_time_start = None
        self._biz_no = None
        self._page_no = None
        self._page_size = None

    @property
    def apply_id(self):
        return self._apply_id

    @apply_id.setter
    def apply_id(self, value):
        self._apply_id = value
    @property
    def apply_time_end(self):
        return self._apply_time_end

    @apply_time_end.setter
    def apply_time_end(self, value):
        self._apply_time_end = value
    @property
    def apply_time_start(self):
        return self._apply_time_start

    @apply_time_start.setter
    def apply_time_start(self, value):
        self._apply_time_start = value
    @property
    def biz_no(self):
        return self._biz_no

    @biz_no.setter
    def biz_no(self, value):
        self._biz_no = value
    @property
    def page_no(self):
        return self._page_no

    @page_no.setter
    def page_no(self, value):
        self._page_no = value
    @property
    def page_size(self):
        return self._page_size

    @page_size.setter
    def page_size(self, value):
        self._page_size = value


    def to_alipay_dict(self):
        params = dict()
        if self.apply_id:
            if hasattr(self.apply_id, 'to_alipay_dict'):
                params['apply_id'] = self.apply_id.to_alipay_dict()
            else:
                params['apply_id'] = self.apply_id
        if self.apply_time_end:
            if hasattr(self.apply_time_end, 'to_alipay_dict'):
                params['apply_time_end'] = self.apply_time_end.to_alipay_dict()
            else:
                params['apply_time_end'] = self.apply_time_end
        if self.apply_time_start:
            if hasattr(self.apply_time_start, 'to_alipay_dict'):
                params['apply_time_start'] = self.apply_time_start.to_alipay_dict()
            else:
                params['apply_time_start'] = self.apply_time_start
        if self.biz_no:
            if hasattr(self.biz_no, 'to_alipay_dict'):
                params['biz_no'] = self.biz_no.to_alipay_dict()
            else:
                params['biz_no'] = self.biz_no
        if self.page_no:
            if hasattr(self.page_no, 'to_alipay_dict'):
                params['page_no'] = self.page_no.to_alipay_dict()
            else:
                params['page_no'] = self.page_no
        if self.page_size:
            if hasattr(self.page_size, 'to_alipay_dict'):
                params['page_size'] = self.page_size.to_alipay_dict()
            else:
                params['page_size'] = self.page_size
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AlipayCommerceCareerOpenbaseBrandrecruitmentQueryModel()
        if 'apply_id' in d:
            o.apply_id = d['apply_id']
        if 'apply_time_end' in d:
            o.apply_time_end = d['apply_time_end']
        if 'apply_time_start' in d:
            o.apply_time_start = d['apply_time_start']
        if 'biz_no' in d:
            o.biz_no = d['biz_no']
        if 'page_no' in d:
            o.page_no = d['page_no']
        if 'page_size' in d:
            o.page_size = d['page_size']
        return o


