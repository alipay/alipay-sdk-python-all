#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class OrderOpenRefundVO(object):

    def __init__(self):
        self._gmt_refund_create = None
        self._gmt_refund_process = None
        self._refund_amt_yuan = None
        self._refund_no = None

    @property
    def gmt_refund_create(self):
        return self._gmt_refund_create

    @gmt_refund_create.setter
    def gmt_refund_create(self, value):
        self._gmt_refund_create = value
    @property
    def gmt_refund_process(self):
        return self._gmt_refund_process

    @gmt_refund_process.setter
    def gmt_refund_process(self, value):
        self._gmt_refund_process = value
    @property
    def refund_amt_yuan(self):
        return self._refund_amt_yuan

    @refund_amt_yuan.setter
    def refund_amt_yuan(self, value):
        self._refund_amt_yuan = value
    @property
    def refund_no(self):
        return self._refund_no

    @refund_no.setter
    def refund_no(self, value):
        self._refund_no = value


    def to_alipay_dict(self):
        params = dict()
        if self.gmt_refund_create:
            if hasattr(self.gmt_refund_create, 'to_alipay_dict'):
                params['gmt_refund_create'] = self.gmt_refund_create.to_alipay_dict()
            else:
                params['gmt_refund_create'] = self.gmt_refund_create
        if self.gmt_refund_process:
            if hasattr(self.gmt_refund_process, 'to_alipay_dict'):
                params['gmt_refund_process'] = self.gmt_refund_process.to_alipay_dict()
            else:
                params['gmt_refund_process'] = self.gmt_refund_process
        if self.refund_amt_yuan:
            if hasattr(self.refund_amt_yuan, 'to_alipay_dict'):
                params['refund_amt_yuan'] = self.refund_amt_yuan.to_alipay_dict()
            else:
                params['refund_amt_yuan'] = self.refund_amt_yuan
        if self.refund_no:
            if hasattr(self.refund_no, 'to_alipay_dict'):
                params['refund_no'] = self.refund_no.to_alipay_dict()
            else:
                params['refund_no'] = self.refund_no
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = OrderOpenRefundVO()
        if 'gmt_refund_create' in d:
            o.gmt_refund_create = d['gmt_refund_create']
        if 'gmt_refund_process' in d:
            o.gmt_refund_process = d['gmt_refund_process']
        if 'refund_amt_yuan' in d:
            o.refund_amt_yuan = d['refund_amt_yuan']
        if 'refund_no' in d:
            o.refund_no = d['refund_no']
        return o


