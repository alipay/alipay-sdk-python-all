#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *
from alipay.aop.api.domain.AgreementModifyField import AgreementModifyField


class AlipayUserAgreementModifyModel(object):

    def __init__(self):
        self._agreement_no = None
        self._modify = None

    @property
    def agreement_no(self):
        return self._agreement_no

    @agreement_no.setter
    def agreement_no(self, value):
        self._agreement_no = value
    @property
    def modify(self):
        return self._modify

    @modify.setter
    def modify(self, value):
        if isinstance(value, list):
            self._modify = list()
            for i in value:
                if isinstance(i, AgreementModifyField):
                    self._modify.append(i)
                else:
                    self._modify.append(AgreementModifyField.from_alipay_dict(i))


    def to_alipay_dict(self):
        params = dict()
        if self.agreement_no:
            if hasattr(self.agreement_no, 'to_alipay_dict'):
                params['agreement_no'] = self.agreement_no.to_alipay_dict()
            else:
                params['agreement_no'] = self.agreement_no
        if self.modify:
            if isinstance(self.modify, list):
                for i in range(0, len(self.modify)):
                    element = self.modify[i]
                    if hasattr(element, 'to_alipay_dict'):
                        self.modify[i] = element.to_alipay_dict()
            if hasattr(self.modify, 'to_alipay_dict'):
                params['modify'] = self.modify.to_alipay_dict()
            else:
                params['modify'] = self.modify
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AlipayUserAgreementModifyModel()
        if 'agreement_no' in d:
            o.agreement_no = d['agreement_no']
        if 'modify' in d:
            o.modify = d['modify']
        return o


