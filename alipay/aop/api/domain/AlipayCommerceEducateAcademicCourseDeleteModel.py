#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class AlipayCommerceEducateAcademicCourseDeleteModel(object):

    def __init__(self):
        self._course_codes = None
        self._inst_id = None

    @property
    def course_codes(self):
        return self._course_codes

    @course_codes.setter
    def course_codes(self, value):
        if isinstance(value, list):
            self._course_codes = list()
            for i in value:
                self._course_codes.append(i)
    @property
    def inst_id(self):
        return self._inst_id

    @inst_id.setter
    def inst_id(self, value):
        self._inst_id = value


    def to_alipay_dict(self):
        params = dict()
        if self.course_codes:
            if isinstance(self.course_codes, list):
                for i in range(0, len(self.course_codes)):
                    element = self.course_codes[i]
                    if hasattr(element, 'to_alipay_dict'):
                        self.course_codes[i] = element.to_alipay_dict()
            if hasattr(self.course_codes, 'to_alipay_dict'):
                params['course_codes'] = self.course_codes.to_alipay_dict()
            else:
                params['course_codes'] = self.course_codes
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
        o = AlipayCommerceEducateAcademicCourseDeleteModel()
        if 'course_codes' in d:
            o.course_codes = d['course_codes']
        if 'inst_id' in d:
            o.inst_id = d['inst_id']
        return o


