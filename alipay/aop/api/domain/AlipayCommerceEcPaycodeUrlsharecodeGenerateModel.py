#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *
from alipay.aop.api.domain.EcEnterprisePayInfo import EcEnterprisePayInfo


class AlipayCommerceEcPaycodeUrlsharecodeGenerateModel(object):

    def __init__(self):
        self._account_id = None
        self._create_share_code = None
        self._enterprise_pay_info = None
        self._single_channel_index = None

    @property
    def account_id(self):
        return self._account_id

    @account_id.setter
    def account_id(self, value):
        self._account_id = value
    @property
    def create_share_code(self):
        return self._create_share_code

    @create_share_code.setter
    def create_share_code(self, value):
        self._create_share_code = value
    @property
    def enterprise_pay_info(self):
        return self._enterprise_pay_info

    @enterprise_pay_info.setter
    def enterprise_pay_info(self, value):
        if isinstance(value, EcEnterprisePayInfo):
            self._enterprise_pay_info = value
        else:
            self._enterprise_pay_info = EcEnterprisePayInfo.from_alipay_dict(value)
    @property
    def single_channel_index(self):
        return self._single_channel_index

    @single_channel_index.setter
    def single_channel_index(self, value):
        if isinstance(value, list):
            self._single_channel_index = list()
            for i in value:
                self._single_channel_index.append(i)


    def to_alipay_dict(self):
        params = dict()
        if self.account_id:
            if hasattr(self.account_id, 'to_alipay_dict'):
                params['account_id'] = self.account_id.to_alipay_dict()
            else:
                params['account_id'] = self.account_id
        if self.create_share_code:
            if hasattr(self.create_share_code, 'to_alipay_dict'):
                params['create_share_code'] = self.create_share_code.to_alipay_dict()
            else:
                params['create_share_code'] = self.create_share_code
        if self.enterprise_pay_info:
            if hasattr(self.enterprise_pay_info, 'to_alipay_dict'):
                params['enterprise_pay_info'] = self.enterprise_pay_info.to_alipay_dict()
            else:
                params['enterprise_pay_info'] = self.enterprise_pay_info
        if self.single_channel_index:
            if isinstance(self.single_channel_index, list):
                for i in range(0, len(self.single_channel_index)):
                    element = self.single_channel_index[i]
                    if hasattr(element, 'to_alipay_dict'):
                        self.single_channel_index[i] = element.to_alipay_dict()
            if hasattr(self.single_channel_index, 'to_alipay_dict'):
                params['single_channel_index'] = self.single_channel_index.to_alipay_dict()
            else:
                params['single_channel_index'] = self.single_channel_index
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AlipayCommerceEcPaycodeUrlsharecodeGenerateModel()
        if 'account_id' in d:
            o.account_id = d['account_id']
        if 'create_share_code' in d:
            o.create_share_code = d['create_share_code']
        if 'enterprise_pay_info' in d:
            o.enterprise_pay_info = d['enterprise_pay_info']
        if 'single_channel_index' in d:
            o.single_channel_index = d['single_channel_index']
        return o


