#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class CareerOpenBasePrecisionLeadBatchDetail(object):

    def __init__(self):
        self._job_id = None
        self._out_biz_no = None
        self._quota_no = None

    @property
    def job_id(self):
        return self._job_id

    @job_id.setter
    def job_id(self, value):
        self._job_id = value
    @property
    def out_biz_no(self):
        return self._out_biz_no

    @out_biz_no.setter
    def out_biz_no(self, value):
        self._out_biz_no = value
    @property
    def quota_no(self):
        return self._quota_no

    @quota_no.setter
    def quota_no(self, value):
        self._quota_no = value


    def to_alipay_dict(self):
        params = dict()
        if self.job_id:
            if hasattr(self.job_id, 'to_alipay_dict'):
                params['job_id'] = self.job_id.to_alipay_dict()
            else:
                params['job_id'] = self.job_id
        if self.out_biz_no:
            if hasattr(self.out_biz_no, 'to_alipay_dict'):
                params['out_biz_no'] = self.out_biz_no.to_alipay_dict()
            else:
                params['out_biz_no'] = self.out_biz_no
        if self.quota_no:
            if hasattr(self.quota_no, 'to_alipay_dict'):
                params['quota_no'] = self.quota_no.to_alipay_dict()
            else:
                params['quota_no'] = self.quota_no
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = CareerOpenBasePrecisionLeadBatchDetail()
        if 'job_id' in d:
            o.job_id = d['job_id']
        if 'out_biz_no' in d:
            o.out_biz_no = d['out_biz_no']
        if 'quota_no' in d:
            o.quota_no = d['quota_no']
        return o


