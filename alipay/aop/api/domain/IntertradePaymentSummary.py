#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *
from alipay.aop.api.domain.IntertradePaymentInvoice import IntertradePaymentInvoice


class IntertradePaymentSummary(object):

    def __init__(self):
        self._invoices = None
        self._summary_bill_no = None

    @property
    def invoices(self):
        return self._invoices

    @invoices.setter
    def invoices(self, value):
        if isinstance(value, list):
            self._invoices = list()
            for i in value:
                if isinstance(i, IntertradePaymentInvoice):
                    self._invoices.append(i)
                else:
                    self._invoices.append(IntertradePaymentInvoice.from_alipay_dict(i))
    @property
    def summary_bill_no(self):
        return self._summary_bill_no

    @summary_bill_no.setter
    def summary_bill_no(self, value):
        self._summary_bill_no = value


    def to_alipay_dict(self):
        params = dict()
        if self.invoices:
            if isinstance(self.invoices, list):
                for i in range(0, len(self.invoices)):
                    element = self.invoices[i]
                    if hasattr(element, 'to_alipay_dict'):
                        self.invoices[i] = element.to_alipay_dict()
            if hasattr(self.invoices, 'to_alipay_dict'):
                params['invoices'] = self.invoices.to_alipay_dict()
            else:
                params['invoices'] = self.invoices
        if self.summary_bill_no:
            if hasattr(self.summary_bill_no, 'to_alipay_dict'):
                params['summary_bill_no'] = self.summary_bill_no.to_alipay_dict()
            else:
                params['summary_bill_no'] = self.summary_bill_no
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = IntertradePaymentSummary()
        if 'invoices' in d:
            o.invoices = d['invoices']
        if 'summary_bill_no' in d:
            o.summary_bill_no = d['summary_bill_no']
        return o


