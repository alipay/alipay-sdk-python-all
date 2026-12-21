#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class AcademicEnrollmentStudentInfo(object):

    def __init__(self):
        self._class_no = None
        self._course_code = None
        self._course_name = None
        self._employee_no = None
        self._semester_id = None
        self._semester_name = None
        self._student_name = None
        self._teacher_name_list = None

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
    def employee_no(self):
        return self._employee_no

    @employee_no.setter
    def employee_no(self, value):
        self._employee_no = value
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
    def student_name(self):
        return self._student_name

    @student_name.setter
    def student_name(self, value):
        self._student_name = value
    @property
    def teacher_name_list(self):
        return self._teacher_name_list

    @teacher_name_list.setter
    def teacher_name_list(self, value):
        if isinstance(value, list):
            self._teacher_name_list = list()
            for i in value:
                self._teacher_name_list.append(i)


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
        if self.employee_no:
            if hasattr(self.employee_no, 'to_alipay_dict'):
                params['employee_no'] = self.employee_no.to_alipay_dict()
            else:
                params['employee_no'] = self.employee_no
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
        if self.student_name:
            if hasattr(self.student_name, 'to_alipay_dict'):
                params['student_name'] = self.student_name.to_alipay_dict()
            else:
                params['student_name'] = self.student_name
        if self.teacher_name_list:
            if isinstance(self.teacher_name_list, list):
                for i in range(0, len(self.teacher_name_list)):
                    element = self.teacher_name_list[i]
                    if hasattr(element, 'to_alipay_dict'):
                        self.teacher_name_list[i] = element.to_alipay_dict()
            if hasattr(self.teacher_name_list, 'to_alipay_dict'):
                params['teacher_name_list'] = self.teacher_name_list.to_alipay_dict()
            else:
                params['teacher_name_list'] = self.teacher_name_list
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AcademicEnrollmentStudentInfo()
        if 'class_no' in d:
            o.class_no = d['class_no']
        if 'course_code' in d:
            o.course_code = d['course_code']
        if 'course_name' in d:
            o.course_name = d['course_name']
        if 'employee_no' in d:
            o.employee_no = d['employee_no']
        if 'semester_id' in d:
            o.semester_id = d['semester_id']
        if 'semester_name' in d:
            o.semester_name = d['semester_name']
        if 'student_name' in d:
            o.student_name = d['student_name']
        if 'teacher_name_list' in d:
            o.teacher_name_list = d['teacher_name_list']
        return o


