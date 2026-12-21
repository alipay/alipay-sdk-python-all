#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse


class AlipayTradeSubscriptionEnableApplyResponse(AlipayResponse):

    def __init__(self):
        super(AlipayTradeSubscriptionEnableApplyResponse, self).__init__()
        self._apply_close_time = None
        self._apply_expire_time = None
        self._apply_finish_time = None
        self._apply_id = None
        self._apply_status = None
        self._apply_time = None
        self._apply_url = None
        self._reject_reason = None

    @property
    def apply_close_time(self):
        return self._apply_close_time

    @apply_close_time.setter
    def apply_close_time(self, value):
        self._apply_close_time = value
    @property
    def apply_expire_time(self):
        return self._apply_expire_time

    @apply_expire_time.setter
    def apply_expire_time(self, value):
        self._apply_expire_time = value
    @property
    def apply_finish_time(self):
        return self._apply_finish_time

    @apply_finish_time.setter
    def apply_finish_time(self, value):
        self._apply_finish_time = value
    @property
    def apply_id(self):
        return self._apply_id

    @apply_id.setter
    def apply_id(self, value):
        self._apply_id = value
    @property
    def apply_status(self):
        return self._apply_status

    @apply_status.setter
    def apply_status(self, value):
        self._apply_status = value
    @property
    def apply_time(self):
        return self._apply_time

    @apply_time.setter
    def apply_time(self, value):
        self._apply_time = value
    @property
    def apply_url(self):
        return self._apply_url

    @apply_url.setter
    def apply_url(self, value):
        self._apply_url = value
    @property
    def reject_reason(self):
        return self._reject_reason

    @reject_reason.setter
    def reject_reason(self, value):
        self._reject_reason = value

    def parse_response_content(self, response_content):
        response = super(AlipayTradeSubscriptionEnableApplyResponse, self).parse_response_content(response_content)
        if 'apply_close_time' in response:
            self.apply_close_time = response['apply_close_time']
        if 'apply_expire_time' in response:
            self.apply_expire_time = response['apply_expire_time']
        if 'apply_finish_time' in response:
            self.apply_finish_time = response['apply_finish_time']
        if 'apply_id' in response:
            self.apply_id = response['apply_id']
        if 'apply_status' in response:
            self.apply_status = response['apply_status']
        if 'apply_time' in response:
            self.apply_time = response['apply_time']
        if 'apply_url' in response:
            self.apply_url = response['apply_url']
        if 'reject_reason' in response:
            self.reject_reason = response['reject_reason']
