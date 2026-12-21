#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse


class AlipayCommerceMedicalSosGuardQueryResponse(AlipayResponse):

    def __init__(self):
        super(AlipayCommerceMedicalSosGuardQueryResponse, self).__init__()
        self._enabled = None
        self._enabled_at = None

    @property
    def enabled(self):
        return self._enabled

    @enabled.setter
    def enabled(self, value):
        self._enabled = value
    @property
    def enabled_at(self):
        return self._enabled_at

    @enabled_at.setter
    def enabled_at(self, value):
        self._enabled_at = value

    def parse_response_content(self, response_content):
        response = super(AlipayCommerceMedicalSosGuardQueryResponse, self).parse_response_content(response_content)
        if 'enabled' in response:
            self.enabled = response['enabled']
        if 'enabled_at' in response:
            self.enabled_at = response['enabled_at']
