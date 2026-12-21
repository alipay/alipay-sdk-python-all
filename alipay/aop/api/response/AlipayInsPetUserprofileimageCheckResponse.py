#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse


class AlipayInsPetUserprofileimageCheckResponse(AlipayResponse):

    def __init__(self):
        super(AlipayInsPetUserprofileimageCheckResponse, self).__init__()
        self._verify_code = None
        self._verify_msg = None

    @property
    def verify_code(self):
        return self._verify_code

    @verify_code.setter
    def verify_code(self, value):
        self._verify_code = value
    @property
    def verify_msg(self):
        return self._verify_msg

    @verify_msg.setter
    def verify_msg(self, value):
        self._verify_msg = value

    def parse_response_content(self, response_content):
        response = super(AlipayInsPetUserprofileimageCheckResponse, self).parse_response_content(response_content)
        if 'verify_code' in response:
            self.verify_code = response['verify_code']
        if 'verify_msg' in response:
            self.verify_msg = response['verify_msg']
