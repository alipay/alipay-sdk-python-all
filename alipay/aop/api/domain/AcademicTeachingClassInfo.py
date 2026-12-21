#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *
from alipay.aop.api.domain.AcademicTeachingClassNodeInfo import AcademicTeachingClassNodeInfo
from alipay.aop.api.domain.AcademicRosterInfo import AcademicRosterInfo


class AcademicTeachingClassInfo(object):

    def __init__(self):
        self._class_no = None
        self._course_code = None
        self._course_name = None
        self._course_type = None
        self._department_list = None
        self._rule_id = None
        self._semester_id = None
        self._semester_name = None
        self._teachers = None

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
    def course_type(self):
        return self._course_type

    @course_type.setter
    def course_type(self, value):
        self._course_type = value
    @property
    def department_list(self):
        return self._department_list

    @department_list.setter
    def department_list(self, value):
        if isinstance(value, list):
            self._department_list = list()
            for i in value:
                if isinstance(i, AcademicTeachingClassNodeInfo):
                    self._department_list.append(i)
                else:
                    self._department_list.append(AcademicTeachingClassNodeInfo.from_alipay_dict(i))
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
    def semester_name(self):
        return self._semester_name

    @semester_name.setter
    def semester_name(self, value):
        self._semester_name = value
    @property
    def teachers(self):
        return self._teachers

    @teachers.setter
    def teachers(self, value):
        if isinstance(value, list):
            self._teachers = list()
            for i in value:
                if isinstance(i, AcademicRosterInfo):
                    self._teachers.append(i)
                else:
                    self._teachers.append(AcademicRosterInfo.from_alipay_dict(i))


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
        if self.course_type:
            if hasattr(self.course_type, 'to_alipay_dict'):
                params['course_type'] = self.course_type.to_alipay_dict()
            else:
                params['course_type'] = self.course_type
        if self.department_list:
            if isinstance(self.department_list, list):
                for i in range(0, len(self.department_list)):
                    element = self.department_list[i]
                    if hasattr(element, 'to_alipay_dict'):
                        self.department_list[i] = element.to_alipay_dict()
            if hasattr(self.department_list, 'to_alipay_dict'):
                params['department_list'] = self.department_list.to_alipay_dict()
            else:
                params['department_list'] = self.department_list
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
        if self.semester_name:
            if hasattr(self.semester_name, 'to_alipay_dict'):
                params['semester_name'] = self.semester_name.to_alipay_dict()
            else:
                params['semester_name'] = self.semester_name
        if self.teachers:
            if isinstance(self.teachers, list):
                for i in range(0, len(self.teachers)):
                    element = self.teachers[i]
                    if hasattr(element, 'to_alipay_dict'):
                        self.teachers[i] = element.to_alipay_dict()
            if hasattr(self.teachers, 'to_alipay_dict'):
                params['teachers'] = self.teachers.to_alipay_dict()
            else:
                params['teachers'] = self.teachers
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AcademicTeachingClassInfo()
        if 'class_no' in d:
            o.class_no = d['class_no']
        if 'course_code' in d:
            o.course_code = d['course_code']
        if 'course_name' in d:
            o.course_name = d['course_name']
        if 'course_type' in d:
            o.course_type = d['course_type']
        if 'department_list' in d:
            o.department_list = d['department_list']
        if 'rule_id' in d:
            o.rule_id = d['rule_id']
        if 'semester_id' in d:
            o.semester_id = d['semester_id']
        if 'semester_name' in d:
            o.semester_name = d['semester_name']
        if 'teachers' in d:
            o.teachers = d['teachers']
        return o


