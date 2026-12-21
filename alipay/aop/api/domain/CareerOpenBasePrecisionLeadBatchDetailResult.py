#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class CareerOpenBasePrecisionLeadBatchDetailResult(object):

    def __init__(self):
        self._desc_msg = None
        self._detail_status = None
        self._job_id = None
        self._merchant_order_no = None
        self._out_biz_no = None
        self._process_time = None
        self._quota_no = None
        self._tagged = None

    @property
    def desc_msg(self):
        return self._desc_msg

    @desc_msg.setter
    def desc_msg(self, value):
        self._desc_msg = value
    @property
    def detail_status(self):
        return self._detail_status

    @detail_status.setter
    def detail_status(self, value):
        self._detail_status = value
    @property
    def job_id(self):
        return self._job_id

    @job_id.setter
    def job_id(self, value):
        self._job_id = value
    @property
    def merchant_order_no(self):
        return self._merchant_order_no

    @merchant_order_no.setter
    def merchant_order_no(self, value):
        self._merchant_order_no = value
    @property
    def out_biz_no(self):
        return self._out_biz_no

    @out_biz_no.setter
    def out_biz_no(self, value):
        self._out_biz_no = value
    @property
    def process_time(self):
        return self._process_time

    @process_time.setter
    def process_time(self, value):
        self._process_time = value
    @property
    def quota_no(self):
        return self._quota_no

    @quota_no.setter
    def quota_no(self, value):
        self._quota_no = value
    @property
    def tagged(self):
        return self._tagged

    @tagged.setter
    def tagged(self, value):
        self._tagged = value


    def to_alipay_dict(self):
        params = dict()
        if self.desc_msg:
            if hasattr(self.desc_msg, 'to_alipay_dict'):
                params['desc_msg'] = self.desc_msg.to_alipay_dict()
            else:
                params['desc_msg'] = self.desc_msg
        if self.detail_status:
            if hasattr(self.detail_status, 'to_alipay_dict'):
                params['detail_status'] = self.detail_status.to_alipay_dict()
            else:
                params['detail_status'] = self.detail_status
        if self.job_id:
            if hasattr(self.job_id, 'to_alipay_dict'):
                params['job_id'] = self.job_id.to_alipay_dict()
            else:
                params['job_id'] = self.job_id
        if self.merchant_order_no:
            if hasattr(self.merchant_order_no, 'to_alipay_dict'):
                params['merchant_order_no'] = self.merchant_order_no.to_alipay_dict()
            else:
                params['merchant_order_no'] = self.merchant_order_no
        if self.out_biz_no:
            if hasattr(self.out_biz_no, 'to_alipay_dict'):
                params['out_biz_no'] = self.out_biz_no.to_alipay_dict()
            else:
                params['out_biz_no'] = self.out_biz_no
        if self.process_time:
            if hasattr(self.process_time, 'to_alipay_dict'):
                params['process_time'] = self.process_time.to_alipay_dict()
            else:
                params['process_time'] = self.process_time
        if self.quota_no:
            if hasattr(self.quota_no, 'to_alipay_dict'):
                params['quota_no'] = self.quota_no.to_alipay_dict()
            else:
                params['quota_no'] = self.quota_no
        if self.tagged:
            if hasattr(self.tagged, 'to_alipay_dict'):
                params['tagged'] = self.tagged.to_alipay_dict()
            else:
                params['tagged'] = self.tagged
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = CareerOpenBasePrecisionLeadBatchDetailResult()
        if 'desc_msg' in d:
            o.desc_msg = d['desc_msg']
        if 'detail_status' in d:
            o.detail_status = d['detail_status']
        if 'job_id' in d:
            o.job_id = d['job_id']
        if 'merchant_order_no' in d:
            o.merchant_order_no = d['merchant_order_no']
        if 'out_biz_no' in d:
            o.out_biz_no = d['out_biz_no']
        if 'process_time' in d:
            o.process_time = d['process_time']
        if 'quota_no' in d:
            o.quota_no = d['quota_no']
        if 'tagged' in d:
            o.tagged = d['tagged']
        return o


