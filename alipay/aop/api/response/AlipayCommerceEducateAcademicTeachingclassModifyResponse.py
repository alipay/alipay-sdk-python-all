#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse


class AlipayCommerceEducateAcademicTeachingclassModifyResponse(AlipayResponse):

    def __init__(self):
        super(AlipayCommerceEducateAcademicTeachingclassModifyResponse, self).__init__()


    def parse_response_content(self, response_content):
        response = super(AlipayCommerceEducateAcademicTeachingclassModifyResponse, self).parse_response_content(response_content)
