#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *
from alipay.aop.api.domain.SubscriptionItem import SubscriptionItem


class AlipayTradeSubscriptionModifyModel(object):

    def __init__(self):
        self._cancel_at_period_end = None
        self._cashier_mode = None
        self._description = None
        self._extend_params = None
        self._grace_period_days = None
        self._insert_days = None
        self._items = None
        self._modify_type = None
        self._next_billing_amount = None
        self._out_request_no = None
        self._pay_amount = None
        self._preserve_billing_cycle = None
        self._refund_amount = None
        self._smid = None
        self._subscribe_title = None
        self._subscription_id = None

    @property
    def cancel_at_period_end(self):
        return self._cancel_at_period_end

    @cancel_at_period_end.setter
    def cancel_at_period_end(self, value):
        self._cancel_at_period_end = value
    @property
    def cashier_mode(self):
        return self._cashier_mode

    @cashier_mode.setter
    def cashier_mode(self, value):
        self._cashier_mode = value
    @property
    def description(self):
        return self._description

    @description.setter
    def description(self, value):
        self._description = value
    @property
    def extend_params(self):
        return self._extend_params

    @extend_params.setter
    def extend_params(self, value):
        self._extend_params = value
    @property
    def grace_period_days(self):
        return self._grace_period_days

    @grace_period_days.setter
    def grace_period_days(self, value):
        self._grace_period_days = value
    @property
    def insert_days(self):
        return self._insert_days

    @insert_days.setter
    def insert_days(self, value):
        self._insert_days = value
    @property
    def items(self):
        return self._items

    @items.setter
    def items(self, value):
        if isinstance(value, list):
            self._items = list()
            for i in value:
                if isinstance(i, SubscriptionItem):
                    self._items.append(i)
                else:
                    self._items.append(SubscriptionItem.from_alipay_dict(i))
    @property
    def modify_type(self):
        return self._modify_type

    @modify_type.setter
    def modify_type(self, value):
        self._modify_type = value
    @property
    def next_billing_amount(self):
        return self._next_billing_amount

    @next_billing_amount.setter
    def next_billing_amount(self, value):
        self._next_billing_amount = value
    @property
    def out_request_no(self):
        return self._out_request_no

    @out_request_no.setter
    def out_request_no(self, value):
        self._out_request_no = value
    @property
    def pay_amount(self):
        return self._pay_amount

    @pay_amount.setter
    def pay_amount(self, value):
        self._pay_amount = value
    @property
    def preserve_billing_cycle(self):
        return self._preserve_billing_cycle

    @preserve_billing_cycle.setter
    def preserve_billing_cycle(self, value):
        self._preserve_billing_cycle = value
    @property
    def refund_amount(self):
        return self._refund_amount

    @refund_amount.setter
    def refund_amount(self, value):
        self._refund_amount = value
    @property
    def smid(self):
        return self._smid

    @smid.setter
    def smid(self, value):
        self._smid = value
    @property
    def subscribe_title(self):
        return self._subscribe_title

    @subscribe_title.setter
    def subscribe_title(self, value):
        self._subscribe_title = value
    @property
    def subscription_id(self):
        return self._subscription_id

    @subscription_id.setter
    def subscription_id(self, value):
        self._subscription_id = value


    def to_alipay_dict(self):
        params = dict()
        if self.cancel_at_period_end:
            if hasattr(self.cancel_at_period_end, 'to_alipay_dict'):
                params['cancel_at_period_end'] = self.cancel_at_period_end.to_alipay_dict()
            else:
                params['cancel_at_period_end'] = self.cancel_at_period_end
        if self.cashier_mode:
            if hasattr(self.cashier_mode, 'to_alipay_dict'):
                params['cashier_mode'] = self.cashier_mode.to_alipay_dict()
            else:
                params['cashier_mode'] = self.cashier_mode
        if self.description:
            if hasattr(self.description, 'to_alipay_dict'):
                params['description'] = self.description.to_alipay_dict()
            else:
                params['description'] = self.description
        if self.extend_params:
            if hasattr(self.extend_params, 'to_alipay_dict'):
                params['extend_params'] = self.extend_params.to_alipay_dict()
            else:
                params['extend_params'] = self.extend_params
        if self.grace_period_days:
            if hasattr(self.grace_period_days, 'to_alipay_dict'):
                params['grace_period_days'] = self.grace_period_days.to_alipay_dict()
            else:
                params['grace_period_days'] = self.grace_period_days
        if self.insert_days:
            if hasattr(self.insert_days, 'to_alipay_dict'):
                params['insert_days'] = self.insert_days.to_alipay_dict()
            else:
                params['insert_days'] = self.insert_days
        if self.items:
            if isinstance(self.items, list):
                for i in range(0, len(self.items)):
                    element = self.items[i]
                    if hasattr(element, 'to_alipay_dict'):
                        self.items[i] = element.to_alipay_dict()
            if hasattr(self.items, 'to_alipay_dict'):
                params['items'] = self.items.to_alipay_dict()
            else:
                params['items'] = self.items
        if self.modify_type:
            if hasattr(self.modify_type, 'to_alipay_dict'):
                params['modify_type'] = self.modify_type.to_alipay_dict()
            else:
                params['modify_type'] = self.modify_type
        if self.next_billing_amount:
            if hasattr(self.next_billing_amount, 'to_alipay_dict'):
                params['next_billing_amount'] = self.next_billing_amount.to_alipay_dict()
            else:
                params['next_billing_amount'] = self.next_billing_amount
        if self.out_request_no:
            if hasattr(self.out_request_no, 'to_alipay_dict'):
                params['out_request_no'] = self.out_request_no.to_alipay_dict()
            else:
                params['out_request_no'] = self.out_request_no
        if self.pay_amount:
            if hasattr(self.pay_amount, 'to_alipay_dict'):
                params['pay_amount'] = self.pay_amount.to_alipay_dict()
            else:
                params['pay_amount'] = self.pay_amount
        if self.preserve_billing_cycle:
            if hasattr(self.preserve_billing_cycle, 'to_alipay_dict'):
                params['preserve_billing_cycle'] = self.preserve_billing_cycle.to_alipay_dict()
            else:
                params['preserve_billing_cycle'] = self.preserve_billing_cycle
        if self.refund_amount:
            if hasattr(self.refund_amount, 'to_alipay_dict'):
                params['refund_amount'] = self.refund_amount.to_alipay_dict()
            else:
                params['refund_amount'] = self.refund_amount
        if self.smid:
            if hasattr(self.smid, 'to_alipay_dict'):
                params['smid'] = self.smid.to_alipay_dict()
            else:
                params['smid'] = self.smid
        if self.subscribe_title:
            if hasattr(self.subscribe_title, 'to_alipay_dict'):
                params['subscribe_title'] = self.subscribe_title.to_alipay_dict()
            else:
                params['subscribe_title'] = self.subscribe_title
        if self.subscription_id:
            if hasattr(self.subscription_id, 'to_alipay_dict'):
                params['subscription_id'] = self.subscription_id.to_alipay_dict()
            else:
                params['subscription_id'] = self.subscription_id
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AlipayTradeSubscriptionModifyModel()
        if 'cancel_at_period_end' in d:
            o.cancel_at_period_end = d['cancel_at_period_end']
        if 'cashier_mode' in d:
            o.cashier_mode = d['cashier_mode']
        if 'description' in d:
            o.description = d['description']
        if 'extend_params' in d:
            o.extend_params = d['extend_params']
        if 'grace_period_days' in d:
            o.grace_period_days = d['grace_period_days']
        if 'insert_days' in d:
            o.insert_days = d['insert_days']
        if 'items' in d:
            o.items = d['items']
        if 'modify_type' in d:
            o.modify_type = d['modify_type']
        if 'next_billing_amount' in d:
            o.next_billing_amount = d['next_billing_amount']
        if 'out_request_no' in d:
            o.out_request_no = d['out_request_no']
        if 'pay_amount' in d:
            o.pay_amount = d['pay_amount']
        if 'preserve_billing_cycle' in d:
            o.preserve_billing_cycle = d['preserve_billing_cycle']
        if 'refund_amount' in d:
            o.refund_amount = d['refund_amount']
        if 'smid' in d:
            o.smid = d['smid']
        if 'subscribe_title' in d:
            o.subscribe_title = d['subscribe_title']
        if 'subscription_id' in d:
            o.subscription_id = d['subscription_id']
        return o


