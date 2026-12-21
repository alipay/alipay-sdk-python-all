#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse


class AlipayCommerceEducateAcademicScheduleModifyResponse(AlipayResponse):

    def __init__(self):
        super(AlipayCommerceEducateAcademicScheduleModifyResponse, self).__init__()


    def parse_response_content(self, response_content):
        response = super(AlipayCommerceEducateAcademicScheduleModifyResponse, self).parse_response_content(response_content)
