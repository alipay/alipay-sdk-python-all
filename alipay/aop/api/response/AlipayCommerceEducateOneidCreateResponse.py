#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse


class AlipayCommerceEducateOneidCreateResponse(AlipayResponse):

    def __init__(self):
        super(AlipayCommerceEducateOneidCreateResponse, self).__init__()
        self._has_authorized = None
        self._request_id = None

    @property
    def has_authorized(self):
        return self._has_authorized

    @has_authorized.setter
    def has_authorized(self, value):
        self._has_authorized = value
    @property
    def request_id(self):
        return self._request_id

    @request_id.setter
    def request_id(self, value):
        self._request_id = value

    def parse_response_content(self, response_content):
        response = super(AlipayCommerceEducateOneidCreateResponse, self).parse_response_content(response_content)
        if 'has_authorized' in response:
            self.has_authorized = response['has_authorized']
        if 'request_id' in response:
            self.request_id = response['request_id']
