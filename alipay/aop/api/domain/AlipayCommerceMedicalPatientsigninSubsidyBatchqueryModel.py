#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class AlipayCommerceMedicalPatientsigninSubsidyBatchqueryModel(object):

    def __init__(self):
        self._signinid_list = None

    @property
    def signinid_list(self):
        return self._signinid_list

    @signinid_list.setter
    def signinid_list(self, value):
        if isinstance(value, list):
            self._signinid_list = list()
            for i in value:
                self._signinid_list.append(i)


    def to_alipay_dict(self):
        params = dict()
        if self.signinid_list:
            if isinstance(self.signinid_list, list):
                for i in range(0, len(self.signinid_list)):
                    element = self.signinid_list[i]
                    if hasattr(element, 'to_alipay_dict'):
                        self.signinid_list[i] = element.to_alipay_dict()
            if hasattr(self.signinid_list, 'to_alipay_dict'):
                params['signinid_list'] = self.signinid_list.to_alipay_dict()
            else:
                params['signinid_list'] = self.signinid_list
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AlipayCommerceMedicalPatientsigninSubsidyBatchqueryModel()
        if 'signinid_list' in d:
            o.signinid_list = d['signinid_list']
        return o


