#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class AlipayCommerceOperationMallhomePointstoreplanQueryModel(object):

    def __init__(self):
        self._confirm_status = None
        self._mall_ids = None
        self._page_no = None
        self._page_size = None

    @property
    def confirm_status(self):
        return self._confirm_status

    @confirm_status.setter
    def confirm_status(self, value):
        self._confirm_status = value
    @property
    def mall_ids(self):
        return self._mall_ids

    @mall_ids.setter
    def mall_ids(self, value):
        if isinstance(value, list):
            self._mall_ids = list()
            for i in value:
                self._mall_ids.append(i)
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
        if self.confirm_status:
            if hasattr(self.confirm_status, 'to_alipay_dict'):
                params['confirm_status'] = self.confirm_status.to_alipay_dict()
            else:
                params['confirm_status'] = self.confirm_status
        if self.mall_ids:
            if isinstance(self.mall_ids, list):
                for i in range(0, len(self.mall_ids)):
                    element = self.mall_ids[i]
                    if hasattr(element, 'to_alipay_dict'):
                        self.mall_ids[i] = element.to_alipay_dict()
            if hasattr(self.mall_ids, 'to_alipay_dict'):
                params['mall_ids'] = self.mall_ids.to_alipay_dict()
            else:
                params['mall_ids'] = self.mall_ids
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
        o = AlipayCommerceOperationMallhomePointstoreplanQueryModel()
        if 'confirm_status' in d:
            o.confirm_status = d['confirm_status']
        if 'mall_ids' in d:
            o.mall_ids = d['mall_ids']
        if 'page_no' in d:
            o.page_no = d['page_no']
        if 'page_size' in d:
            o.page_size = d['page_size']
        return o


