#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *
from alipay.aop.api.domain.AcademicCourse import AcademicCourse


class AlipayCommerceEducateAcademicCourseCreateModel(object):

    def __init__(self):
        self._courses = None
        self._inst_id = None

    @property
    def courses(self):
        return self._courses

    @courses.setter
    def courses(self, value):
        if isinstance(value, list):
            self._courses = list()
            for i in value:
                if isinstance(i, AcademicCourse):
                    self._courses.append(i)
                else:
                    self._courses.append(AcademicCourse.from_alipay_dict(i))
    @property
    def inst_id(self):
        return self._inst_id

    @inst_id.setter
    def inst_id(self, value):
        self._inst_id = value


    def to_alipay_dict(self):
        params = dict()
        if self.courses:
            if isinstance(self.courses, list):
                for i in range(0, len(self.courses)):
                    element = self.courses[i]
                    if hasattr(element, 'to_alipay_dict'):
                        self.courses[i] = element.to_alipay_dict()
            if hasattr(self.courses, 'to_alipay_dict'):
                params['courses'] = self.courses.to_alipay_dict()
            else:
                params['courses'] = self.courses
        if self.inst_id:
            if hasattr(self.inst_id, 'to_alipay_dict'):
                params['inst_id'] = self.inst_id.to_alipay_dict()
            else:
                params['inst_id'] = self.inst_id
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AlipayCommerceEducateAcademicCourseCreateModel()
        if 'courses' in d:
            o.courses = d['courses']
        if 'inst_id' in d:
            o.inst_id = d['inst_id']
        return o


