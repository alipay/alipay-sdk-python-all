#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse


class AlipayCommerceEducateOneidQueryResponse(AlipayResponse):

    def __init__(self):
        super(AlipayCommerceEducateOneidQueryResponse, self).__init__()
        self._auth_status = None
        self._one_id = None

    @property
    def auth_status(self):
        return self._auth_status

    @auth_status.setter
    def auth_status(self, value):
        self._auth_status = value
    @property
    def one_id(self):
        return self._one_id

    @one_id.setter
    def one_id(self, value):
        self._one_id = value

    def parse_response_content(self, response_content):
        response = super(AlipayCommerceEducateOneidQueryResponse, self).parse_response_content(response_content)
        if 'auth_status' in response:
            self.auth_status = response['auth_status']
        if 'one_id' in response:
            self.one_id = response['one_id']
