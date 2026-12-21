#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse


class AlipayInsPetUserprofileCreateResponse(AlipayResponse):

    def __init__(self):
        super(AlipayInsPetUserprofileCreateResponse, self).__init__()
        self._identify_id = None
        self._pet_id = None

    @property
    def identify_id(self):
        return self._identify_id

    @identify_id.setter
    def identify_id(self, value):
        self._identify_id = value
    @property
    def pet_id(self):
        return self._pet_id

    @pet_id.setter
    def pet_id(self, value):
        self._pet_id = value

    def parse_response_content(self, response_content):
        response = super(AlipayInsPetUserprofileCreateResponse, self).parse_response_content(response_content)
        if 'identify_id' in response:
            self.identify_id = response['identify_id']
        if 'pet_id' in response:
            self.pet_id = response['pet_id']
