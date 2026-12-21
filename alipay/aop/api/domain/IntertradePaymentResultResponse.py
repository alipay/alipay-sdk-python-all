#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *
from alipay.aop.api.domain.IntertradePaymentSummary import IntertradePaymentSummary


class IntertradePaymentResultResponse(object):

    def __init__(self):
        self._amount_cent = None
        self._commodity_code = None
        self._currency = None
        self._event_key = None
        self._event_type = None
        self._instance_id = None
        self._out_bill_no = None
        self._out_order_id = None
        self._payment_status = None
        self._receivable_no = None
        self._settled_at = None
        self._site = None
        self._source_type = None
        self._source_uid = None
        self._summaries = None

    @property
    def amount_cent(self):
        return self._amount_cent

    @amount_cent.setter
    def amount_cent(self, value):
        self._amount_cent = value
    @property
    def commodity_code(self):
        return self._commodity_code

    @commodity_code.setter
    def commodity_code(self, value):
        self._commodity_code = value
    @property
    def currency(self):
        return self._currency

    @currency.setter
    def currency(self, value):
        self._currency = value
    @property
    def event_key(self):
        return self._event_key

    @event_key.setter
    def event_key(self, value):
        self._event_key = value
    @property
    def event_type(self):
        return self._event_type

    @event_type.setter
    def event_type(self, value):
        self._event_type = value
    @property
    def instance_id(self):
        return self._instance_id

    @instance_id.setter
    def instance_id(self, value):
        self._instance_id = value
    @property
    def out_bill_no(self):
        return self._out_bill_no

    @out_bill_no.setter
    def out_bill_no(self, value):
        self._out_bill_no = value
    @property
    def out_order_id(self):
        return self._out_order_id

    @out_order_id.setter
    def out_order_id(self, value):
        self._out_order_id = value
    @property
    def payment_status(self):
        return self._payment_status

    @payment_status.setter
    def payment_status(self, value):
        self._payment_status = value
    @property
    def receivable_no(self):
        return self._receivable_no

    @receivable_no.setter
    def receivable_no(self, value):
        self._receivable_no = value
    @property
    def settled_at(self):
        return self._settled_at

    @settled_at.setter
    def settled_at(self, value):
        self._settled_at = value
    @property
    def site(self):
        return self._site

    @site.setter
    def site(self, value):
        self._site = value
    @property
    def source_type(self):
        return self._source_type

    @source_type.setter
    def source_type(self, value):
        self._source_type = value
    @property
    def source_uid(self):
        return self._source_uid

    @source_uid.setter
    def source_uid(self, value):
        self._source_uid = value
    @property
    def summaries(self):
        return self._summaries

    @summaries.setter
    def summaries(self, value):
        if isinstance(value, list):
            self._summaries = list()
            for i in value:
                if isinstance(i, IntertradePaymentSummary):
                    self._summaries.append(i)
                else:
                    self._summaries.append(IntertradePaymentSummary.from_alipay_dict(i))


    def to_alipay_dict(self):
        params = dict()
        if self.amount_cent:
            if hasattr(self.amount_cent, 'to_alipay_dict'):
                params['amount_cent'] = self.amount_cent.to_alipay_dict()
            else:
                params['amount_cent'] = self.amount_cent
        if self.commodity_code:
            if hasattr(self.commodity_code, 'to_alipay_dict'):
                params['commodity_code'] = self.commodity_code.to_alipay_dict()
            else:
                params['commodity_code'] = self.commodity_code
        if self.currency:
            if hasattr(self.currency, 'to_alipay_dict'):
                params['currency'] = self.currency.to_alipay_dict()
            else:
                params['currency'] = self.currency
        if self.event_key:
            if hasattr(self.event_key, 'to_alipay_dict'):
                params['event_key'] = self.event_key.to_alipay_dict()
            else:
                params['event_key'] = self.event_key
        if self.event_type:
            if hasattr(self.event_type, 'to_alipay_dict'):
                params['event_type'] = self.event_type.to_alipay_dict()
            else:
                params['event_type'] = self.event_type
        if self.instance_id:
            if hasattr(self.instance_id, 'to_alipay_dict'):
                params['instance_id'] = self.instance_id.to_alipay_dict()
            else:
                params['instance_id'] = self.instance_id
        if self.out_bill_no:
            if hasattr(self.out_bill_no, 'to_alipay_dict'):
                params['out_bill_no'] = self.out_bill_no.to_alipay_dict()
            else:
                params['out_bill_no'] = self.out_bill_no
        if self.out_order_id:
            if hasattr(self.out_order_id, 'to_alipay_dict'):
                params['out_order_id'] = self.out_order_id.to_alipay_dict()
            else:
                params['out_order_id'] = self.out_order_id
        if self.payment_status:
            if hasattr(self.payment_status, 'to_alipay_dict'):
                params['payment_status'] = self.payment_status.to_alipay_dict()
            else:
                params['payment_status'] = self.payment_status
        if self.receivable_no:
            if hasattr(self.receivable_no, 'to_alipay_dict'):
                params['receivable_no'] = self.receivable_no.to_alipay_dict()
            else:
                params['receivable_no'] = self.receivable_no
        if self.settled_at:
            if hasattr(self.settled_at, 'to_alipay_dict'):
                params['settled_at'] = self.settled_at.to_alipay_dict()
            else:
                params['settled_at'] = self.settled_at
        if self.site:
            if hasattr(self.site, 'to_alipay_dict'):
                params['site'] = self.site.to_alipay_dict()
            else:
                params['site'] = self.site
        if self.source_type:
            if hasattr(self.source_type, 'to_alipay_dict'):
                params['source_type'] = self.source_type.to_alipay_dict()
            else:
                params['source_type'] = self.source_type
        if self.source_uid:
            if hasattr(self.source_uid, 'to_alipay_dict'):
                params['source_uid'] = self.source_uid.to_alipay_dict()
            else:
                params['source_uid'] = self.source_uid
        if self.summaries:
            if isinstance(self.summaries, list):
                for i in range(0, len(self.summaries)):
                    element = self.summaries[i]
                    if hasattr(element, 'to_alipay_dict'):
                        self.summaries[i] = element.to_alipay_dict()
            if hasattr(self.summaries, 'to_alipay_dict'):
                params['summaries'] = self.summaries.to_alipay_dict()
            else:
                params['summaries'] = self.summaries
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = IntertradePaymentResultResponse()
        if 'amount_cent' in d:
            o.amount_cent = d['amount_cent']
        if 'commodity_code' in d:
            o.commodity_code = d['commodity_code']
        if 'currency' in d:
            o.currency = d['currency']
        if 'event_key' in d:
            o.event_key = d['event_key']
        if 'event_type' in d:
            o.event_type = d['event_type']
        if 'instance_id' in d:
            o.instance_id = d['instance_id']
        if 'out_bill_no' in d:
            o.out_bill_no = d['out_bill_no']
        if 'out_order_id' in d:
            o.out_order_id = d['out_order_id']
        if 'payment_status' in d:
            o.payment_status = d['payment_status']
        if 'receivable_no' in d:
            o.receivable_no = d['receivable_no']
        if 'settled_at' in d:
            o.settled_at = d['settled_at']
        if 'site' in d:
            o.site = d['site']
        if 'source_type' in d:
            o.source_type = d['source_type']
        if 'source_uid' in d:
            o.source_uid = d['source_uid']
        if 'summaries' in d:
            o.summaries = d['summaries']
        return o


