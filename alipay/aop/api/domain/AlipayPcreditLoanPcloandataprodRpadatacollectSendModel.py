#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class AlipayPcreditLoanPcloandataprodRpadatacollectSendModel(object):

    def __init__(self):
        self._file_list = None
        self._indicator_file_list = None
        self._indicator_report_url = None
        self._indicator_secret = None
        self._inst_code = None
        self._nsrsbh = None
        self._request_id = None
        self._secret = None
        self._tax_file_list = None
        self._tax_indicator_file_list = None
        self._tax_indicator_secret = None
        self._tax_secret = None
        self._tax_total_num = None
        self._timestamp_biz = None
        self._total_num = None

    @property
    def file_list(self):
        return self._file_list

    @file_list.setter
    def file_list(self, value):
        if isinstance(value, list):
            self._file_list = list()
            for i in value:
                self._file_list.append(i)
    @property
    def indicator_file_list(self):
        return self._indicator_file_list

    @indicator_file_list.setter
    def indicator_file_list(self, value):
        if isinstance(value, list):
            self._indicator_file_list = list()
            for i in value:
                self._indicator_file_list.append(i)
    @property
    def indicator_report_url(self):
        return self._indicator_report_url

    @indicator_report_url.setter
    def indicator_report_url(self, value):
        self._indicator_report_url = value
    @property
    def indicator_secret(self):
        return self._indicator_secret

    @indicator_secret.setter
    def indicator_secret(self, value):
        self._indicator_secret = value
    @property
    def inst_code(self):
        return self._inst_code

    @inst_code.setter
    def inst_code(self, value):
        self._inst_code = value
    @property
    def nsrsbh(self):
        return self._nsrsbh

    @nsrsbh.setter
    def nsrsbh(self, value):
        self._nsrsbh = value
    @property
    def request_id(self):
        return self._request_id

    @request_id.setter
    def request_id(self, value):
        self._request_id = value
    @property
    def secret(self):
        return self._secret

    @secret.setter
    def secret(self, value):
        self._secret = value
    @property
    def tax_file_list(self):
        return self._tax_file_list

    @tax_file_list.setter
    def tax_file_list(self, value):
        if isinstance(value, list):
            self._tax_file_list = list()
            for i in value:
                self._tax_file_list.append(i)
    @property
    def tax_indicator_file_list(self):
        return self._tax_indicator_file_list

    @tax_indicator_file_list.setter
    def tax_indicator_file_list(self, value):
        if isinstance(value, list):
            self._tax_indicator_file_list = list()
            for i in value:
                self._tax_indicator_file_list.append(i)
    @property
    def tax_indicator_secret(self):
        return self._tax_indicator_secret

    @tax_indicator_secret.setter
    def tax_indicator_secret(self, value):
        self._tax_indicator_secret = value
    @property
    def tax_secret(self):
        return self._tax_secret

    @tax_secret.setter
    def tax_secret(self, value):
        self._tax_secret = value
    @property
    def tax_total_num(self):
        return self._tax_total_num

    @tax_total_num.setter
    def tax_total_num(self, value):
        self._tax_total_num = value
    @property
    def timestamp_biz(self):
        return self._timestamp_biz

    @timestamp_biz.setter
    def timestamp_biz(self, value):
        self._timestamp_biz = value
    @property
    def total_num(self):
        return self._total_num

    @total_num.setter
    def total_num(self, value):
        self._total_num = value


    def to_alipay_dict(self):
        params = dict()
        if self.file_list:
            if isinstance(self.file_list, list):
                for i in range(0, len(self.file_list)):
                    element = self.file_list[i]
                    if hasattr(element, 'to_alipay_dict'):
                        self.file_list[i] = element.to_alipay_dict()
            if hasattr(self.file_list, 'to_alipay_dict'):
                params['file_list'] = self.file_list.to_alipay_dict()
            else:
                params['file_list'] = self.file_list
        if self.indicator_file_list:
            if isinstance(self.indicator_file_list, list):
                for i in range(0, len(self.indicator_file_list)):
                    element = self.indicator_file_list[i]
                    if hasattr(element, 'to_alipay_dict'):
                        self.indicator_file_list[i] = element.to_alipay_dict()
            if hasattr(self.indicator_file_list, 'to_alipay_dict'):
                params['indicator_file_list'] = self.indicator_file_list.to_alipay_dict()
            else:
                params['indicator_file_list'] = self.indicator_file_list
        if self.indicator_report_url:
            if hasattr(self.indicator_report_url, 'to_alipay_dict'):
                params['indicator_report_url'] = self.indicator_report_url.to_alipay_dict()
            else:
                params['indicator_report_url'] = self.indicator_report_url
        if self.indicator_secret:
            if hasattr(self.indicator_secret, 'to_alipay_dict'):
                params['indicator_secret'] = self.indicator_secret.to_alipay_dict()
            else:
                params['indicator_secret'] = self.indicator_secret
        if self.inst_code:
            if hasattr(self.inst_code, 'to_alipay_dict'):
                params['inst_code'] = self.inst_code.to_alipay_dict()
            else:
                params['inst_code'] = self.inst_code
        if self.nsrsbh:
            if hasattr(self.nsrsbh, 'to_alipay_dict'):
                params['nsrsbh'] = self.nsrsbh.to_alipay_dict()
            else:
                params['nsrsbh'] = self.nsrsbh
        if self.request_id:
            if hasattr(self.request_id, 'to_alipay_dict'):
                params['request_id'] = self.request_id.to_alipay_dict()
            else:
                params['request_id'] = self.request_id
        if self.secret:
            if hasattr(self.secret, 'to_alipay_dict'):
                params['secret'] = self.secret.to_alipay_dict()
            else:
                params['secret'] = self.secret
        if self.tax_file_list:
            if isinstance(self.tax_file_list, list):
                for i in range(0, len(self.tax_file_list)):
                    element = self.tax_file_list[i]
                    if hasattr(element, 'to_alipay_dict'):
                        self.tax_file_list[i] = element.to_alipay_dict()
            if hasattr(self.tax_file_list, 'to_alipay_dict'):
                params['tax_file_list'] = self.tax_file_list.to_alipay_dict()
            else:
                params['tax_file_list'] = self.tax_file_list
        if self.tax_indicator_file_list:
            if isinstance(self.tax_indicator_file_list, list):
                for i in range(0, len(self.tax_indicator_file_list)):
                    element = self.tax_indicator_file_list[i]
                    if hasattr(element, 'to_alipay_dict'):
                        self.tax_indicator_file_list[i] = element.to_alipay_dict()
            if hasattr(self.tax_indicator_file_list, 'to_alipay_dict'):
                params['tax_indicator_file_list'] = self.tax_indicator_file_list.to_alipay_dict()
            else:
                params['tax_indicator_file_list'] = self.tax_indicator_file_list
        if self.tax_indicator_secret:
            if hasattr(self.tax_indicator_secret, 'to_alipay_dict'):
                params['tax_indicator_secret'] = self.tax_indicator_secret.to_alipay_dict()
            else:
                params['tax_indicator_secret'] = self.tax_indicator_secret
        if self.tax_secret:
            if hasattr(self.tax_secret, 'to_alipay_dict'):
                params['tax_secret'] = self.tax_secret.to_alipay_dict()
            else:
                params['tax_secret'] = self.tax_secret
        if self.tax_total_num:
            if hasattr(self.tax_total_num, 'to_alipay_dict'):
                params['tax_total_num'] = self.tax_total_num.to_alipay_dict()
            else:
                params['tax_total_num'] = self.tax_total_num
        if self.timestamp_biz:
            if hasattr(self.timestamp_biz, 'to_alipay_dict'):
                params['timestamp_biz'] = self.timestamp_biz.to_alipay_dict()
            else:
                params['timestamp_biz'] = self.timestamp_biz
        if self.total_num:
            if hasattr(self.total_num, 'to_alipay_dict'):
                params['total_num'] = self.total_num.to_alipay_dict()
            else:
                params['total_num'] = self.total_num
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AlipayPcreditLoanPcloandataprodRpadatacollectSendModel()
        if 'file_list' in d:
            o.file_list = d['file_list']
        if 'indicator_file_list' in d:
            o.indicator_file_list = d['indicator_file_list']
        if 'indicator_report_url' in d:
            o.indicator_report_url = d['indicator_report_url']
        if 'indicator_secret' in d:
            o.indicator_secret = d['indicator_secret']
        if 'inst_code' in d:
            o.inst_code = d['inst_code']
        if 'nsrsbh' in d:
            o.nsrsbh = d['nsrsbh']
        if 'request_id' in d:
            o.request_id = d['request_id']
        if 'secret' in d:
            o.secret = d['secret']
        if 'tax_file_list' in d:
            o.tax_file_list = d['tax_file_list']
        if 'tax_indicator_file_list' in d:
            o.tax_indicator_file_list = d['tax_indicator_file_list']
        if 'tax_indicator_secret' in d:
            o.tax_indicator_secret = d['tax_indicator_secret']
        if 'tax_secret' in d:
            o.tax_secret = d['tax_secret']
        if 'tax_total_num' in d:
            o.tax_total_num = d['tax_total_num']
        if 'timestamp_biz' in d:
            o.timestamp_biz = d['timestamp_biz']
        if 'total_num' in d:
            o.total_num = d['total_num']
        return o


