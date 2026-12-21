#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *
from alipay.aop.api.domain.SubscriptionItem import SubscriptionItem


class AlipayTradeSubscriptionCreateModel(object):

    def __init__(self):
        self._cashier_mode = None
        self._customer_id = None
        self._deduct_type = None
        self._effective_type = None
        self._extend_params = None
        self._first_period_days = None
        self._grace_period_days = None
        self._items = None
        self._metadata = None
        self._pay_amount = None
        self._scheduled_effective_time = None
        self._smid = None
        self._subscribe_title = None
        self._trial_desc = None
        self._trial_period_days = None

    @property
    def cashier_mode(self):
        return self._cashier_mode

    @cashier_mode.setter
    def cashier_mode(self, value):
        self._cashier_mode = value
    @property
    def customer_id(self):
        return self._customer_id

    @customer_id.setter
    def customer_id(self, value):
        self._customer_id = value
    @property
    def deduct_type(self):
        return self._deduct_type

    @deduct_type.setter
    def deduct_type(self, value):
        self._deduct_type = value
    @property
    def effective_type(self):
        return self._effective_type

    @effective_type.setter
    def effective_type(self, value):
        self._effective_type = value
    @property
    def extend_params(self):
        return self._extend_params

    @extend_params.setter
    def extend_params(self, value):
        self._extend_params = value
    @property
    def first_period_days(self):
        return self._first_period_days

    @first_period_days.setter
    def first_period_days(self, value):
        self._first_period_days = value
    @property
    def grace_period_days(self):
        return self._grace_period_days

    @grace_period_days.setter
    def grace_period_days(self, value):
        self._grace_period_days = value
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
    def metadata(self):
        return self._metadata

    @metadata.setter
    def metadata(self, value):
        self._metadata = value
    @property
    def pay_amount(self):
        return self._pay_amount

    @pay_amount.setter
    def pay_amount(self, value):
        self._pay_amount = value
    @property
    def scheduled_effective_time(self):
        return self._scheduled_effective_time

    @scheduled_effective_time.setter
    def scheduled_effective_time(self, value):
        self._scheduled_effective_time = value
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
    def trial_desc(self):
        return self._trial_desc

    @trial_desc.setter
    def trial_desc(self, value):
        self._trial_desc = value
    @property
    def trial_period_days(self):
        return self._trial_period_days

    @trial_period_days.setter
    def trial_period_days(self, value):
        self._trial_period_days = value


    def to_alipay_dict(self):
        params = dict()
        if self.cashier_mode:
            if hasattr(self.cashier_mode, 'to_alipay_dict'):
                params['cashier_mode'] = self.cashier_mode.to_alipay_dict()
            else:
                params['cashier_mode'] = self.cashier_mode
        if self.customer_id:
            if hasattr(self.customer_id, 'to_alipay_dict'):
                params['customer_id'] = self.customer_id.to_alipay_dict()
            else:
                params['customer_id'] = self.customer_id
        if self.deduct_type:
            if hasattr(self.deduct_type, 'to_alipay_dict'):
                params['deduct_type'] = self.deduct_type.to_alipay_dict()
            else:
                params['deduct_type'] = self.deduct_type
        if self.effective_type:
            if hasattr(self.effective_type, 'to_alipay_dict'):
                params['effective_type'] = self.effective_type.to_alipay_dict()
            else:
                params['effective_type'] = self.effective_type
        if self.extend_params:
            if hasattr(self.extend_params, 'to_alipay_dict'):
                params['extend_params'] = self.extend_params.to_alipay_dict()
            else:
                params['extend_params'] = self.extend_params
        if self.first_period_days:
            if hasattr(self.first_period_days, 'to_alipay_dict'):
                params['first_period_days'] = self.first_period_days.to_alipay_dict()
            else:
                params['first_period_days'] = self.first_period_days
        if self.grace_period_days:
            if hasattr(self.grace_period_days, 'to_alipay_dict'):
                params['grace_period_days'] = self.grace_period_days.to_alipay_dict()
            else:
                params['grace_period_days'] = self.grace_period_days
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
        if self.metadata:
            if hasattr(self.metadata, 'to_alipay_dict'):
                params['metadata'] = self.metadata.to_alipay_dict()
            else:
                params['metadata'] = self.metadata
        if self.pay_amount:
            if hasattr(self.pay_amount, 'to_alipay_dict'):
                params['pay_amount'] = self.pay_amount.to_alipay_dict()
            else:
                params['pay_amount'] = self.pay_amount
        if self.scheduled_effective_time:
            if hasattr(self.scheduled_effective_time, 'to_alipay_dict'):
                params['scheduled_effective_time'] = self.scheduled_effective_time.to_alipay_dict()
            else:
                params['scheduled_effective_time'] = self.scheduled_effective_time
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
        if self.trial_desc:
            if hasattr(self.trial_desc, 'to_alipay_dict'):
                params['trial_desc'] = self.trial_desc.to_alipay_dict()
            else:
                params['trial_desc'] = self.trial_desc
        if self.trial_period_days:
            if hasattr(self.trial_period_days, 'to_alipay_dict'):
                params['trial_period_days'] = self.trial_period_days.to_alipay_dict()
            else:
                params['trial_period_days'] = self.trial_period_days
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AlipayTradeSubscriptionCreateModel()
        if 'cashier_mode' in d:
            o.cashier_mode = d['cashier_mode']
        if 'customer_id' in d:
            o.customer_id = d['customer_id']
        if 'deduct_type' in d:
            o.deduct_type = d['deduct_type']
        if 'effective_type' in d:
            o.effective_type = d['effective_type']
        if 'extend_params' in d:
            o.extend_params = d['extend_params']
        if 'first_period_days' in d:
            o.first_period_days = d['first_period_days']
        if 'grace_period_days' in d:
            o.grace_period_days = d['grace_period_days']
        if 'items' in d:
            o.items = d['items']
        if 'metadata' in d:
            o.metadata = d['metadata']
        if 'pay_amount' in d:
            o.pay_amount = d['pay_amount']
        if 'scheduled_effective_time' in d:
            o.scheduled_effective_time = d['scheduled_effective_time']
        if 'smid' in d:
            o.smid = d['smid']
        if 'subscribe_title' in d:
            o.subscribe_title = d['subscribe_title']
        if 'trial_desc' in d:
            o.trial_desc = d['trial_desc']
        if 'trial_period_days' in d:
            o.trial_period_days = d['trial_period_days']
        return o


