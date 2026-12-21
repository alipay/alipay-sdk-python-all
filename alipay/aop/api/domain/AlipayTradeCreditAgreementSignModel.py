#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class AlipayTradeCreditAgreementSignModel(object):

    def __init__(self):
        self._out_request_no = None
        self._return_schema = None
        self._service_id = None

    @property
    def out_request_no(self):
        return self._out_request_no

    @out_request_no.setter
    def out_request_no(self, value):
        self._out_request_no = value
    @property
    def return_schema(self):
        return self._return_schema

    @return_schema.setter
    def return_schema(self, value):
        self._return_schema = value
    @property
    def service_id(self):
        return self._service_id

    @service_id.setter
    def service_id(self, value):
        self._service_id = value


    def to_alipay_dict(self):
        params = dict()
        if self.out_request_no:
            if hasattr(self.out_request_no, 'to_alipay_dict'):
                params['out_request_no'] = self.out_request_no.to_alipay_dict()
            else:
                params['out_request_no'] = self.out_request_no
        if self.return_schema:
            if hasattr(self.return_schema, 'to_alipay_dict'):
                params['return_schema'] = self.return_schema.to_alipay_dict()
            else:
                params['return_schema'] = self.return_schema
        if self.service_id:
            if hasattr(self.service_id, 'to_alipay_dict'):
                params['service_id'] = self.service_id.to_alipay_dict()
            else:
                params['service_id'] = self.service_id
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AlipayTradeCreditAgreementSignModel()
        if 'out_request_no' in d:
            o.out_request_no = d['out_request_no']
        if 'return_schema' in d:
            o.return_schema = d['return_schema']
        if 'service_id' in d:
            o.service_id = d['service_id']
        return o


