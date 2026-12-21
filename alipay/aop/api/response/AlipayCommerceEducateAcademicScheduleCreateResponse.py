#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse


class AlipayCommerceEducateAcademicScheduleCreateResponse(AlipayResponse):

    def __init__(self):
        super(AlipayCommerceEducateAcademicScheduleCreateResponse, self).__init__()
        self._schedule_id = None

    @property
    def schedule_id(self):
        return self._schedule_id

    @schedule_id.setter
    def schedule_id(self, value):
        self._schedule_id = value

    def parse_response_content(self, response_content):
        response = super(AlipayCommerceEducateAcademicScheduleCreateResponse, self).parse_response_content(response_content)
        if 'schedule_id' in response:
            self.schedule_id = response['schedule_id']
