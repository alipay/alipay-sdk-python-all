#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *
from alipay.aop.api.domain.SubscriptionQueryItem import SubscriptionQueryItem
from alipay.aop.api.domain.SubscriptionQueryItem import SubscriptionQueryItem
from alipay.aop.api.domain.SubscriptionQueryPendingItem import SubscriptionQueryPendingItem


class Subscription(object):

    def __init__(self):
        self._cancel_at_period_end = None
        self._canceled_date = None
        self._created = None
        self._current_period_end = None
        self._current_period_start = None
        self._customer_id = None
        self._deduct_type = None
        self._effective_type = None
        self._grace_period_days = None
        self._grace_period_end = None
        self._in_overlay = None
        self._items = None
        self._metadata = None
        self._overlay_items = None
        self._pending_items = None
        self._smid = None
        self._start_date = None
        self._subscribe_title = None
        self._subscription_id = None
        self._subscription_status = None
        self._trial_end = None
        self._trial_start = None

    @property
    def cancel_at_period_end(self):
        return self._cancel_at_period_end

    @cancel_at_period_end.setter
    def cancel_at_period_end(self, value):
        self._cancel_at_period_end = value
    @property
    def canceled_date(self):
        return self._canceled_date

    @canceled_date.setter
    def canceled_date(self, value):
        self._canceled_date = value
    @property
    def created(self):
        return self._created

    @created.setter
    def created(self, value):
        self._created = value
    @property
    def current_period_end(self):
        return self._current_period_end

    @current_period_end.setter
    def current_period_end(self, value):
        self._current_period_end = value
    @property
    def current_period_start(self):
        return self._current_period_start

    @current_period_start.setter
    def current_period_start(self, value):
        self._current_period_start = value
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
    def grace_period_days(self):
        return self._grace_period_days

    @grace_period_days.setter
    def grace_period_days(self, value):
        self._grace_period_days = value
    @property
    def grace_period_end(self):
        return self._grace_period_end

    @grace_period_end.setter
    def grace_period_end(self, value):
        self._grace_period_end = value
    @property
    def in_overlay(self):
        return self._in_overlay

    @in_overlay.setter
    def in_overlay(self, value):
        self._in_overlay = value
    @property
    def items(self):
        return self._items

    @items.setter
    def items(self, value):
        if isinstance(value, list):
            self._items = list()
            for i in value:
                if isinstance(i, SubscriptionQueryItem):
                    self._items.append(i)
                else:
                    self._items.append(SubscriptionQueryItem.from_alipay_dict(i))
    @property
    def metadata(self):
        return self._metadata

    @metadata.setter
    def metadata(self, value):
        self._metadata = value
    @property
    def overlay_items(self):
        return self._overlay_items

    @overlay_items.setter
    def overlay_items(self, value):
        if isinstance(value, list):
            self._overlay_items = list()
            for i in value:
                if isinstance(i, SubscriptionQueryItem):
                    self._overlay_items.append(i)
                else:
                    self._overlay_items.append(SubscriptionQueryItem.from_alipay_dict(i))
    @property
    def pending_items(self):
        return self._pending_items

    @pending_items.setter
    def pending_items(self, value):
        if isinstance(value, list):
            self._pending_items = list()
            for i in value:
                if isinstance(i, SubscriptionQueryPendingItem):
                    self._pending_items.append(i)
                else:
                    self._pending_items.append(SubscriptionQueryPendingItem.from_alipay_dict(i))
    @property
    def smid(self):
        return self._smid

    @smid.setter
    def smid(self, value):
        self._smid = value
    @property
    def start_date(self):
        return self._start_date

    @start_date.setter
    def start_date(self, value):
        self._start_date = value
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
    @property
    def subscription_status(self):
        return self._subscription_status

    @subscription_status.setter
    def subscription_status(self, value):
        self._subscription_status = value
    @property
    def trial_end(self):
        return self._trial_end

    @trial_end.setter
    def trial_end(self, value):
        self._trial_end = value
    @property
    def trial_start(self):
        return self._trial_start

    @trial_start.setter
    def trial_start(self, value):
        self._trial_start = value


    def to_alipay_dict(self):
        params = dict()
        if self.cancel_at_period_end:
            if hasattr(self.cancel_at_period_end, 'to_alipay_dict'):
                params['cancel_at_period_end'] = self.cancel_at_period_end.to_alipay_dict()
            else:
                params['cancel_at_period_end'] = self.cancel_at_period_end
        if self.canceled_date:
            if hasattr(self.canceled_date, 'to_alipay_dict'):
                params['canceled_date'] = self.canceled_date.to_alipay_dict()
            else:
                params['canceled_date'] = self.canceled_date
        if self.created:
            if hasattr(self.created, 'to_alipay_dict'):
                params['created'] = self.created.to_alipay_dict()
            else:
                params['created'] = self.created
        if self.current_period_end:
            if hasattr(self.current_period_end, 'to_alipay_dict'):
                params['current_period_end'] = self.current_period_end.to_alipay_dict()
            else:
                params['current_period_end'] = self.current_period_end
        if self.current_period_start:
            if hasattr(self.current_period_start, 'to_alipay_dict'):
                params['current_period_start'] = self.current_period_start.to_alipay_dict()
            else:
                params['current_period_start'] = self.current_period_start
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
        if self.grace_period_days:
            if hasattr(self.grace_period_days, 'to_alipay_dict'):
                params['grace_period_days'] = self.grace_period_days.to_alipay_dict()
            else:
                params['grace_period_days'] = self.grace_period_days
        if self.grace_period_end:
            if hasattr(self.grace_period_end, 'to_alipay_dict'):
                params['grace_period_end'] = self.grace_period_end.to_alipay_dict()
            else:
                params['grace_period_end'] = self.grace_period_end
        if self.in_overlay:
            if hasattr(self.in_overlay, 'to_alipay_dict'):
                params['in_overlay'] = self.in_overlay.to_alipay_dict()
            else:
                params['in_overlay'] = self.in_overlay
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
        if self.overlay_items:
            if isinstance(self.overlay_items, list):
                for i in range(0, len(self.overlay_items)):
                    element = self.overlay_items[i]
                    if hasattr(element, 'to_alipay_dict'):
                        self.overlay_items[i] = element.to_alipay_dict()
            if hasattr(self.overlay_items, 'to_alipay_dict'):
                params['overlay_items'] = self.overlay_items.to_alipay_dict()
            else:
                params['overlay_items'] = self.overlay_items
        if self.pending_items:
            if isinstance(self.pending_items, list):
                for i in range(0, len(self.pending_items)):
                    element = self.pending_items[i]
                    if hasattr(element, 'to_alipay_dict'):
                        self.pending_items[i] = element.to_alipay_dict()
            if hasattr(self.pending_items, 'to_alipay_dict'):
                params['pending_items'] = self.pending_items.to_alipay_dict()
            else:
                params['pending_items'] = self.pending_items
        if self.smid:
            if hasattr(self.smid, 'to_alipay_dict'):
                params['smid'] = self.smid.to_alipay_dict()
            else:
                params['smid'] = self.smid
        if self.start_date:
            if hasattr(self.start_date, 'to_alipay_dict'):
                params['start_date'] = self.start_date.to_alipay_dict()
            else:
                params['start_date'] = self.start_date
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
        if self.subscription_status:
            if hasattr(self.subscription_status, 'to_alipay_dict'):
                params['subscription_status'] = self.subscription_status.to_alipay_dict()
            else:
                params['subscription_status'] = self.subscription_status
        if self.trial_end:
            if hasattr(self.trial_end, 'to_alipay_dict'):
                params['trial_end'] = self.trial_end.to_alipay_dict()
            else:
                params['trial_end'] = self.trial_end
        if self.trial_start:
            if hasattr(self.trial_start, 'to_alipay_dict'):
                params['trial_start'] = self.trial_start.to_alipay_dict()
            else:
                params['trial_start'] = self.trial_start
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = Subscription()
        if 'cancel_at_period_end' in d:
            o.cancel_at_period_end = d['cancel_at_period_end']
        if 'canceled_date' in d:
            o.canceled_date = d['canceled_date']
        if 'created' in d:
            o.created = d['created']
        if 'current_period_end' in d:
            o.current_period_end = d['current_period_end']
        if 'current_period_start' in d:
            o.current_period_start = d['current_period_start']
        if 'customer_id' in d:
            o.customer_id = d['customer_id']
        if 'deduct_type' in d:
            o.deduct_type = d['deduct_type']
        if 'effective_type' in d:
            o.effective_type = d['effective_type']
        if 'grace_period_days' in d:
            o.grace_period_days = d['grace_period_days']
        if 'grace_period_end' in d:
            o.grace_period_end = d['grace_period_end']
        if 'in_overlay' in d:
            o.in_overlay = d['in_overlay']
        if 'items' in d:
            o.items = d['items']
        if 'metadata' in d:
            o.metadata = d['metadata']
        if 'overlay_items' in d:
            o.overlay_items = d['overlay_items']
        if 'pending_items' in d:
            o.pending_items = d['pending_items']
        if 'smid' in d:
            o.smid = d['smid']
        if 'start_date' in d:
            o.start_date = d['start_date']
        if 'subscribe_title' in d:
            o.subscribe_title = d['subscribe_title']
        if 'subscription_id' in d:
            o.subscription_id = d['subscription_id']
        if 'subscription_status' in d:
            o.subscription_status = d['subscription_status']
        if 'trial_end' in d:
            o.trial_end = d['trial_end']
        if 'trial_start' in d:
            o.trial_start = d['trial_start']
        return o


