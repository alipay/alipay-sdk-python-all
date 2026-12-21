#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class AlipayCommerceMedicalHaodfimOnlinestatusQueryModel(object):

    def __init__(self):
        self._hdf_account_id = None
        self._im_source = None

    @property
    def hdf_account_id(self):
        return self._hdf_account_id

    @hdf_account_id.setter
    def hdf_account_id(self, value):
        self._hdf_account_id = value
    @property
    def im_source(self):
        return self._im_source

    @im_source.setter
    def im_source(self, value):
        self._im_source = value


    def to_alipay_dict(self):
        params = dict()
        if self.hdf_account_id:
            if hasattr(self.hdf_account_id, 'to_alipay_dict'):
                params['hdf_account_id'] = self.hdf_account_id.to_alipay_dict()
            else:
                params['hdf_account_id'] = self.hdf_account_id
        if self.im_source:
            if hasattr(self.im_source, 'to_alipay_dict'):
                params['im_source'] = self.im_source.to_alipay_dict()
            else:
                params['im_source'] = self.im_source
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AlipayCommerceMedicalHaodfimOnlinestatusQueryModel()
        if 'hdf_account_id' in d:
            o.hdf_account_id = d['hdf_account_id']
        if 'im_source' in d:
            o.im_source = d['im_source']
        return o


