#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class AlipayCommerceEducateAcademicTeachingclassQueryModel(object):

    def __init__(self):
        self._class_no = None
        self._course_code = None
        self._course_name = None
        self._has_rule = None
        self._inst_id = None
        self._page_no = None
        self._page_size = None
        self._rule_id = None
        self._semester_id = None
        self._teacher_employee_no = None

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
    def course_name(self):
        return self._course_name

    @course_name.setter
    def course_name(self, value):
        self._course_name = value
    @property
    def has_rule(self):
        return self._has_rule

    @has_rule.setter
    def has_rule(self, value):
        self._has_rule = value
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
    def rule_id(self):
        return self._rule_id

    @rule_id.setter
    def rule_id(self, value):
        self._rule_id = value
    @property
    def semester_id(self):
        return self._semester_id

    @semester_id.setter
    def semester_id(self, value):
        self._semester_id = value
    @property
    def teacher_employee_no(self):
        return self._teacher_employee_no

    @teacher_employee_no.setter
    def teacher_employee_no(self, value):
        self._teacher_employee_no = value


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
        if self.course_name:
            if hasattr(self.course_name, 'to_alipay_dict'):
                params['course_name'] = self.course_name.to_alipay_dict()
            else:
                params['course_name'] = self.course_name
        if self.has_rule:
            if hasattr(self.has_rule, 'to_alipay_dict'):
                params['has_rule'] = self.has_rule.to_alipay_dict()
            else:
                params['has_rule'] = self.has_rule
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
        if self.rule_id:
            if hasattr(self.rule_id, 'to_alipay_dict'):
                params['rule_id'] = self.rule_id.to_alipay_dict()
            else:
                params['rule_id'] = self.rule_id
        if self.semester_id:
            if hasattr(self.semester_id, 'to_alipay_dict'):
                params['semester_id'] = self.semester_id.to_alipay_dict()
            else:
                params['semester_id'] = self.semester_id
        if self.teacher_employee_no:
            if hasattr(self.teacher_employee_no, 'to_alipay_dict'):
                params['teacher_employee_no'] = self.teacher_employee_no.to_alipay_dict()
            else:
                params['teacher_employee_no'] = self.teacher_employee_no
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AlipayCommerceEducateAcademicTeachingclassQueryModel()
        if 'class_no' in d:
            o.class_no = d['class_no']
        if 'course_code' in d:
            o.course_code = d['course_code']
        if 'course_name' in d:
            o.course_name = d['course_name']
        if 'has_rule' in d:
            o.has_rule = d['has_rule']
        if 'inst_id' in d:
            o.inst_id = d['inst_id']
        if 'page_no' in d:
            o.page_no = d['page_no']
        if 'page_size' in d:
            o.page_size = d['page_size']
        if 'rule_id' in d:
            o.rule_id = d['rule_id']
        if 'semester_id' in d:
            o.semester_id = d['semester_id']
        if 'teacher_employee_no' in d:
            o.teacher_employee_no = d['teacher_employee_no']
        return o


