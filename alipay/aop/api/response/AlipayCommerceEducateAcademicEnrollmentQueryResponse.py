#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse
from alipay.aop.api.domain.AcademicEnrollmentStudentInfo import AcademicEnrollmentStudentInfo


class AlipayCommerceEducateAcademicEnrollmentQueryResponse(AlipayResponse):

    def __init__(self):
        super(AlipayCommerceEducateAcademicEnrollmentQueryResponse, self).__init__()
        self._student_list = None
        self._total = None

    @property
    def student_list(self):
        return self._student_list

    @student_list.setter
    def student_list(self, value):
        if isinstance(value, list):
            self._student_list = list()
            for i in value:
                if isinstance(i, AcademicEnrollmentStudentInfo):
                    self._student_list.append(i)
                else:
                    self._student_list.append(AcademicEnrollmentStudentInfo.from_alipay_dict(i))
    @property
    def total(self):
        return self._total

    @total.setter
    def total(self, value):
        self._total = value

    def parse_response_content(self, response_content):
        response = super(AlipayCommerceEducateAcademicEnrollmentQueryResponse, self).parse_response_content(response_content)
        if 'student_list' in response:
            self.student_list = response['student_list']
        if 'total' in response:
            self.total = response['total']
