#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse


class AlipayMsaasMediarecogAivisionrecgActivationcodeQueryResponse(AlipayResponse):

    def __init__(self):
        super(AlipayMsaasMediarecogAivisionrecgActivationcodeQueryResponse, self).__init__()
        self._file_url = None
        self._generate_time = None
        self._total_count = None

    @property
    def file_url(self):
        return self._file_url

    @file_url.setter
    def file_url(self, value):
        self._file_url = value
    @property
    def generate_time(self):
        return self._generate_time

    @generate_time.setter
    def generate_time(self, value):
        self._generate_time = value
    @property
    def total_count(self):
        return self._total_count

    @total_count.setter
    def total_count(self, value):
        self._total_count = value

    def parse_response_content(self, response_content):
        response = super(AlipayMsaasMediarecogAivisionrecgActivationcodeQueryResponse, self).parse_response_content(response_content)
        if 'file_url' in response:
            self.file_url = response['file_url']
        if 'generate_time' in response:
            self.generate_time = response['generate_time']
        if 'total_count' in response:
            self.total_count = response['total_count']
