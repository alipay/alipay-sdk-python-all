#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class AlipayCommerceEducateAcademicEnrollmentQueryModel(object):

    def __init__(self):
        self._class_no = None
        self._course_code = None
        self._inst_id = None
        self._page_no = None
        self._page_size = None
        self._student_employee_no = None
        self._student_name = None

    @property
    def class_no(self):
        return self._class_no

    @class_no.setter
    def class_no(self, value):
        self._class_no = value
    @property
    def course_code(self):
        return self._course_code

    @course_code.setter
    def course_code(self, value):
        self._course_code = value
    @property
    def inst_id(self):
        return self._inst_id

    @inst_id.setter
    def inst_id(self, value):
        self._inst_id = value
    @property
    def page_no(self):
        return self._page_no

    @page_no.setter
    def page_no(self, value):
        self._page_no = value
    @property
    def page_size(self):
        return self._page_size

    @page_size.setter
    def page_size(self, value):
        self._page_size = value
    @property
    def student_employee_no(self):
        return self._student_employee_no

    @student_employee_no.setter
    def student_employee_no(self, value):
        self._student_employee_no = value
    @property
    def student_name(self):
        return self._student_name

    @student_name.setter
    def student_name(self, value):
        self._student_name = value


    def to_alipay_dict(self):
        params = dict()
        if self.class_no:
            if hasattr(self.class_no, 'to_alipay_dict'):
                params['class_no'] = self.class_no.to_alipay_dict()
            else:
                params['class_no'] = self.class_no
        if self.course_code:
            if hasattr(self.course_code, 'to_alipay_dict'):
                params['course_code'] = self.course_code.to_alipay_dict()
            else:
                params['course_code'] = self.course_code
        if self.inst_id:
            if hasattr(self.inst_id, 'to_alipay_dict'):
                params['inst_id'] = self.inst_id.to_alipay_dict()
            else:
                params['inst_id'] = self.inst_id
        if self.page_no:
            if hasattr(self.page_no, 'to_alipay_dict'):
                params['page_no'] = self.page_no.to_alipay_dict()
            else:
                params['page_no'] = self.page_no
        if self.page_size:
            if hasattr(self.page_size, 'to_alipay_dict'):
                params['page_size'] = self.page_size.to_alipay_dict()
            else:
                params['page_size'] = self.page_size
        if self.student_employee_no:
            if hasattr(self.student_employee_no, 'to_alipay_dict'):
                params['student_employee_no'] = self.student_employee_no.to_alipay_dict()
            else:
                params['student_employee_no'] = self.student_employee_no
        if self.student_name:
            if hasattr(self.student_name, 'to_alipay_dict'):
                params['student_name'] = self.student_name.to_alipay_dict()
            else:
                params['student_name'] = self.student_name
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AlipayCommerceEducateAcademicEnrollmentQueryModel()
        if 'class_no' in d:
            o.class_no = d['class_no']
        if 'course_code' in d:
            o.course_code = d['course_code']
        if 'inst_id' in d:
            o.inst_id = d['inst_id']
        if 'page_no' in d:
            o.page_no = d['page_no']
        if 'page_size' in d:
            o.page_size = d['page_size']
        if 'student_employee_no' in d:
            o.student_employee_no = d['student_employee_no']
        if 'student_name' in d:
            o.student_name = d['student_name']
        return o


