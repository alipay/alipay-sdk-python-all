#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse


class AlipayOpenSpNfcexpoprodContentCheckResponse(AlipayResponse):

    def __init__(self):
        super(AlipayOpenSpNfcexpoprodContentCheckResponse, self).__init__()
        self._audit_batch_id = None

    @property
    def audit_batch_id(self):
        return self._audit_batch_id

    @audit_batch_id.setter
    def audit_batch_id(self, value):
        self._audit_batch_id = value

    def parse_response_content(self, response_content):
        response = super(AlipayOpenSpNfcexpoprodContentCheckResponse, self).parse_response_content(response_content)
        if 'audit_batch_id' in response:
            self.audit_batch_id = response['audit_batch_id']
