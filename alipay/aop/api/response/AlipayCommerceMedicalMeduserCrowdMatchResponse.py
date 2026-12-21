#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse


class AlipayCommerceMedicalMeduserCrowdMatchResponse(AlipayResponse):

    def __init__(self):
        super(AlipayCommerceMedicalMeduserCrowdMatchResponse, self).__init__()
        self._detail = None
        self._hit = None
        self._reason = None

    @property
    def detail(self):
        return self._detail

    @detail.setter
    def detail(self, value):
        self._detail = value
    @property
    def hit(self):
        return self._hit

    @hit.setter
    def hit(self, value):
        self._hit = value
    @property
    def reason(self):
        return self._reason

    @reason.setter
    def reason(self, value):
        self._reason = value

    def parse_response_content(self, response_content):
        response = super(AlipayCommerceMedicalMeduserCrowdMatchResponse, self).parse_response_content(response_content)
        if 'detail' in response:
            self.detail = response['detail']
        if 'hit' in response:
            self.hit = response['hit']
        if 'reason' in response:
            self.reason = response['reason']
