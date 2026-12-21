#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse


class AlipayInsPetUserprofileDetectResponse(AlipayResponse):

    def __init__(self):
        super(AlipayInsPetUserprofileDetectResponse, self).__init__()
        self._has_profile = None

    @property
    def has_profile(self):
        return self._has_profile

    @has_profile.setter
    def has_profile(self, value):
        self._has_profile = value

    def parse_response_content(self, response_content):
        response = super(AlipayInsPetUserprofileDetectResponse, self).parse_response_content(response_content)
        if 'has_profile' in response:
            self.has_profile = response['has_profile']
