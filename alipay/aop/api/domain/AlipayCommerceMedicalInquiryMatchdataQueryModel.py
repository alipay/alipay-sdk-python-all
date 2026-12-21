#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class AlipayCommerceMedicalInquiryMatchdataQueryModel(object):

    def __init__(self):
        self._data_type = None
        self._hospital_id = None
        self._isv_code = None
        self._original_id_list = None
        self._platform_code = None

    @property
    def data_type(self):
        return self._data_type

    @data_type.setter
    def data_type(self, value):
        self._data_type = value
    @property
    def hospital_id(self):
        return self._hospital_id

    @hospital_id.setter
    def hospital_id(self, value):
        self._hospital_id = value
    @property
    def isv_code(self):
        return self._isv_code

    @isv_code.setter
    def isv_code(self, value):
        self._isv_code = value
    @property
    def original_id_list(self):
        return self._original_id_list

    @original_id_list.setter
    def original_id_list(self, value):
        if isinstance(value, list):
            self._original_id_list = list()
            for i in value:
                self._original_id_list.append(i)
    @property
    def platform_code(self):
        return self._platform_code

    @platform_code.setter
    def platform_code(self, value):
        self._platform_code = value


    def to_alipay_dict(self):
        params = dict()
        if self.data_type:
            if hasattr(self.data_type, 'to_alipay_dict'):
                params['data_type'] = self.data_type.to_alipay_dict()
            else:
                params['data_type'] = self.data_type
        if self.hospital_id:
            if hasattr(self.hospital_id, 'to_alipay_dict'):
                params['hospital_id'] = self.hospital_id.to_alipay_dict()
            else:
                params['hospital_id'] = self.hospital_id
        if self.isv_code:
            if hasattr(self.isv_code, 'to_alipay_dict'):
                params['isv_code'] = self.isv_code.to_alipay_dict()
            else:
                params['isv_code'] = self.isv_code
        if self.original_id_list:
            if isinstance(self.original_id_list, list):
                for i in range(0, len(self.original_id_list)):
                    element = self.original_id_list[i]
                    if hasattr(element, 'to_alipay_dict'):
                        self.original_id_list[i] = element.to_alipay_dict()
            if hasattr(self.original_id_list, 'to_alipay_dict'):
                params['original_id_list'] = self.original_id_list.to_alipay_dict()
            else:
                params['original_id_list'] = self.original_id_list
        if self.platform_code:
            if hasattr(self.platform_code, 'to_alipay_dict'):
                params['platform_code'] = self.platform_code.to_alipay_dict()
            else:
                params['platform_code'] = self.platform_code
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AlipayCommerceMedicalInquiryMatchdataQueryModel()
        if 'data_type' in d:
            o.data_type = d['data_type']
        if 'hospital_id' in d:
            o.hospital_id = d['hospital_id']
        if 'isv_code' in d:
            o.isv_code = d['isv_code']
        if 'original_id_list' in d:
            o.original_id_list = d['original_id_list']
        if 'platform_code' in d:
            o.platform_code = d['platform_code']
        return o


