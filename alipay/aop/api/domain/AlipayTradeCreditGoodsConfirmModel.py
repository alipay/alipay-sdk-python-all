#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *
from alipay.aop.api.domain.CreditFileData import CreditFileData


class AlipayTradeCreditGoodsConfirmModel(object):

    def __init__(self):
        self._credit_assessment = None
        self._credit_biz_order_id = None
        self._file_data = None

    @property
    def credit_assessment(self):
        return self._credit_assessment

    @credit_assessment.setter
    def credit_assessment(self, value):
        self._credit_assessment = value
    @property
    def credit_biz_order_id(self):
        return self._credit_biz_order_id

    @credit_biz_order_id.setter
    def credit_biz_order_id(self, value):
        self._credit_biz_order_id = value
    @property
    def file_data(self):
        return self._file_data

    @file_data.setter
    def file_data(self, value):
        if isinstance(value, list):
            self._file_data = list()
            for i in value:
                if isinstance(i, CreditFileData):
                    self._file_data.append(i)
                else:
                    self._file_data.append(CreditFileData.from_alipay_dict(i))


    def to_alipay_dict(self):
        params = dict()
        if self.credit_assessment:
            if hasattr(self.credit_assessment, 'to_alipay_dict'):
                params['credit_assessment'] = self.credit_assessment.to_alipay_dict()
            else:
                params['credit_assessment'] = self.credit_assessment
        if self.credit_biz_order_id:
            if hasattr(self.credit_biz_order_id, 'to_alipay_dict'):
                params['credit_biz_order_id'] = self.credit_biz_order_id.to_alipay_dict()
            else:
                params['credit_biz_order_id'] = self.credit_biz_order_id
        if self.file_data:
            if isinstance(self.file_data, list):
                for i in range(0, len(self.file_data)):
                    element = self.file_data[i]
                    if hasattr(element, 'to_alipay_dict'):
                        self.file_data[i] = element.to_alipay_dict()
            if hasattr(self.file_data, 'to_alipay_dict'):
                params['file_data'] = self.file_data.to_alipay_dict()
            else:
                params['file_data'] = self.file_data
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AlipayTradeCreditGoodsConfirmModel()
        if 'credit_assessment' in d:
            o.credit_assessment = d['credit_assessment']
        if 'credit_biz_order_id' in d:
            o.credit_biz_order_id = d['credit_biz_order_id']
        if 'file_data' in d:
            o.file_data = d['file_data']
        return o


