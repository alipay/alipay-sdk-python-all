#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *
from alipay.aop.api.domain.AdressInfo import AdressInfo
from alipay.aop.api.domain.FenceInfo import FenceInfo
from alipay.aop.api.domain.EcMccInfo import EcMccInfo


class AlipayCommerceEcShoppoolRuleshopQueryModel(object):

    def __init__(self):
        self._address_info = None
        self._enterprise_id = None
        self._fence_info = None
        self._mcc_list = None
        self._shop_name = None
        self._standard_id = None
        self._trade_pid_list = None

    @property
    def address_info(self):
        return self._address_info

    @address_info.setter
    def address_info(self, value):
        if isinstance(value, AdressInfo):
            self._address_info = value
        else:
            self._address_info = AdressInfo.from_alipay_dict(value)
    @property
    def enterprise_id(self):
        return self._enterprise_id

    @enterprise_id.setter
    def enterprise_id(self, value):
        self._enterprise_id = value
    @property
    def fence_info(self):
        return self._fence_info

    @fence_info.setter
    def fence_info(self, value):
        if isinstance(value, FenceInfo):
            self._fence_info = value
        else:
            self._fence_info = FenceInfo.from_alipay_dict(value)
    @property
    def mcc_list(self):
        return self._mcc_list

    @mcc_list.setter
    def mcc_list(self, value):
        if isinstance(value, list):
            self._mcc_list = list()
            for i in value:
                if isinstance(i, EcMccInfo):
                    self._mcc_list.append(i)
                else:
                    self._mcc_list.append(EcMccInfo.from_alipay_dict(i))
    @property
    def shop_name(self):
        return self._shop_name

    @shop_name.setter
    def shop_name(self, value):
        self._shop_name = value
    @property
    def standard_id(self):
        return self._standard_id

    @standard_id.setter
    def standard_id(self, value):
        self._standard_id = value
    @property
    def trade_pid_list(self):
        return self._trade_pid_list

    @trade_pid_list.setter
    def trade_pid_list(self, value):
        if isinstance(value, list):
            self._trade_pid_list = list()
            for i in value:
                self._trade_pid_list.append(i)


    def to_alipay_dict(self):
        params = dict()
        if self.address_info:
            if hasattr(self.address_info, 'to_alipay_dict'):
                params['address_info'] = self.address_info.to_alipay_dict()
            else:
                params['address_info'] = self.address_info
        if self.enterprise_id:
            if hasattr(self.enterprise_id, 'to_alipay_dict'):
                params['enterprise_id'] = self.enterprise_id.to_alipay_dict()
            else:
                params['enterprise_id'] = self.enterprise_id
        if self.fence_info:
            if hasattr(self.fence_info, 'to_alipay_dict'):
                params['fence_info'] = self.fence_info.to_alipay_dict()
            else:
                params['fence_info'] = self.fence_info
        if self.mcc_list:
            if isinstance(self.mcc_list, list):
                for i in range(0, len(self.mcc_list)):
                    element = self.mcc_list[i]
                    if hasattr(element, 'to_alipay_dict'):
                        self.mcc_list[i] = element.to_alipay_dict()
            if hasattr(self.mcc_list, 'to_alipay_dict'):
                params['mcc_list'] = self.mcc_list.to_alipay_dict()
            else:
                params['mcc_list'] = self.mcc_list
        if self.shop_name:
            if hasattr(self.shop_name, 'to_alipay_dict'):
                params['shop_name'] = self.shop_name.to_alipay_dict()
            else:
                params['shop_name'] = self.shop_name
        if self.standard_id:
            if hasattr(self.standard_id, 'to_alipay_dict'):
                params['standard_id'] = self.standard_id.to_alipay_dict()
            else:
                params['standard_id'] = self.standard_id
        if self.trade_pid_list:
            if isinstance(self.trade_pid_list, list):
                for i in range(0, len(self.trade_pid_list)):
                    element = self.trade_pid_list[i]
                    if hasattr(element, 'to_alipay_dict'):
                        self.trade_pid_list[i] = element.to_alipay_dict()
            if hasattr(self.trade_pid_list, 'to_alipay_dict'):
                params['trade_pid_list'] = self.trade_pid_list.to_alipay_dict()
            else:
                params['trade_pid_list'] = self.trade_pid_list
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AlipayCommerceEcShoppoolRuleshopQueryModel()
        if 'address_info' in d:
            o.address_info = d['address_info']
        if 'enterprise_id' in d:
            o.enterprise_id = d['enterprise_id']
        if 'fence_info' in d:
            o.fence_info = d['fence_info']
        if 'mcc_list' in d:
            o.mcc_list = d['mcc_list']
        if 'shop_name' in d:
            o.shop_name = d['shop_name']
        if 'standard_id' in d:
            o.standard_id = d['standard_id']
        if 'trade_pid_list' in d:
            o.trade_pid_list = d['trade_pid_list']
        return o


