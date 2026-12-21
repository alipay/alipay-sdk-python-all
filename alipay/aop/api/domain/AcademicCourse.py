#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class AcademicCourse(object):

    def __init__(self):
        self._course_code = None
        self._course_name = None
        self._course_type = None

    @property
    def course_code(self):
        return self._course_code

    @course_code.setter
    def course_code(self, value):
        self._course_code = value
    @property
    def course_name(self):
        return self._course_name

    @course_name.setter
    def course_name(self, value):
        self._course_name = value
    @property
    def course_type(self):
        return self._course_type

    @course_type.setter
    def course_type(self, value):
        self._course_type = value


    def to_alipay_dict(self):
        params = dict()
        if self.course_code:
            if hasattr(self.course_code, 'to_alipay_dict'):
                params['course_code'] = self.course_code.to_alipay_dict()
            else:
                params['course_code'] = self.course_code
        if self.course_name:
            if hasattr(self.course_name, 'to_alipay_dict'):
                params['course_name'] = self.course_name.to_alipay_dict()
            else:
                params['course_name'] = self.course_name
        if self.course_type:
            if hasattr(self.course_type, 'to_alipay_dict'):
                params['course_type'] = self.course_type.to_alipay_dict()
            else:
                params['course_type'] = self.course_type
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AcademicCourse()
        if 'course_code' in d:
            o.course_code = d['course_code']
        if 'course_name' in d:
            o.course_name = d['course_name']
        if 'course_type' in d:
            o.course_type = d['course_type']
        return o


