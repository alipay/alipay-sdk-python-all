#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse


class AlipayCommerceEducateAcademicTeachingclassCreateResponse(AlipayResponse):

    def __init__(self):
        super(AlipayCommerceEducateAcademicTeachingclassCreateResponse, self).__init__()
        self._teaching_class_id = None

    @property
    def teaching_class_id(self):
        return self._teaching_class_id

    @teaching_class_id.setter
    def teaching_class_id(self, value):
        self._teaching_class_id = value

    def parse_response_content(self, response_content):
        response = super(AlipayCommerceEducateAcademicTeachingclassCreateResponse, self).parse_response_content(response_content)
        if 'teaching_class_id' in response:
            self.teaching_class_id = response['teaching_class_id']
