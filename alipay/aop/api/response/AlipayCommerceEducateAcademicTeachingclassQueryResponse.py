#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse
from alipay.aop.api.domain.AcademicTeachingClassInfo import AcademicTeachingClassInfo


class AlipayCommerceEducateAcademicTeachingclassQueryResponse(AlipayResponse):

    def __init__(self):
        super(AlipayCommerceEducateAcademicTeachingclassQueryResponse, self).__init__()
        self._teaching_class_list = None
        self._total = None

    @property
    def teaching_class_list(self):
        return self._teaching_class_list

    @teaching_class_list.setter
    def teaching_class_list(self, value):
        if isinstance(value, list):
            self._teaching_class_list = list()
            for i in value:
                if isinstance(i, AcademicTeachingClassInfo):
                    self._teaching_class_list.append(i)
                else:
                    self._teaching_class_list.append(AcademicTeachingClassInfo.from_alipay_dict(i))
    @property
    def total(self):
        return self._total

    @total.setter
    def total(self, value):
        self._total = value

    def parse_response_content(self, response_content):
        response = super(AlipayCommerceEducateAcademicTeachingclassQueryResponse, self).parse_response_content(response_content)
        if 'teaching_class_list' in response:
            self.teaching_class_list = response['teaching_class_list']
        if 'total' in response:
            self.total = response['total']
