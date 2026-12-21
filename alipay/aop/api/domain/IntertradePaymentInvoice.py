#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class IntertradePaymentInvoice(object):

    def __init__(self):
        self._face_amount_cent = None
        self._face_currency = None
        self._invoice_id = None
        self._related_amount_cent = None
        self._related_currency = None

    @property
    def face_amount_cent(self):
        return self._face_amount_cent

    @face_amount_cent.setter
    def face_amount_cent(self, value):
        self._face_amount_cent = value
    @property
    def face_currency(self):
        return self._face_currency

    @face_currency.setter
    def face_currency(self, value):
        self._face_currency = value
    @property
    def invoice_id(self):
        return self._invoice_id

    @invoice_id.setter
    def invoice_id(self, value):
        self._invoice_id = value
    @property
    def related_amount_cent(self):
        return self._related_amount_cent

    @related_amount_cent.setter
    def related_amount_cent(self, value):
        self._related_amount_cent = value
    @property
    def related_currency(self):
        return self._related_currency

    @related_currency.setter
    def related_currency(self, value):
        self._related_currency = value


    def to_alipay_dict(self):
        params = dict()
        if self.face_amount_cent:
            if hasattr(self.face_amount_cent, 'to_alipay_dict'):
                params['face_amount_cent'] = self.face_amount_cent.to_alipay_dict()
            else:
                params['face_amount_cent'] = self.face_amount_cent
        if self.face_currency:
            if hasattr(self.face_currency, 'to_alipay_dict'):
                params['face_currency'] = self.face_currency.to_alipay_dict()
            else:
                params['face_currency'] = self.face_currency
        if self.invoice_id:
            if hasattr(self.invoice_id, 'to_alipay_dict'):
                params['invoice_id'] = self.invoice_id.to_alipay_dict()
            else:
                params['invoice_id'] = self.invoice_id
        if self.related_amount_cent:
            if hasattr(self.related_amount_cent, 'to_alipay_dict'):
                params['related_amount_cent'] = self.related_amount_cent.to_alipay_dict()
            else:
                params['related_amount_cent'] = self.related_amount_cent
        if self.related_currency:
            if hasattr(self.related_currency, 'to_alipay_dict'):
                params['related_currency'] = self.related_currency.to_alipay_dict()
            else:
                params['related_currency'] = self.related_currency
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = IntertradePaymentInvoice()
        if 'face_amount_cent' in d:
            o.face_amount_cent = d['face_amount_cent']
        if 'face_currency' in d:
            o.face_currency = d['face_currency']
        if 'invoice_id' in d:
            o.invoice_id = d['invoice_id']
        if 'related_amount_cent' in d:
            o.related_amount_cent = d['related_amount_cent']
        if 'related_currency' in d:
            o.related_currency = d['related_currency']
        return o


