#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class AlipayCommerceEducateAcademicTeachingclassCreateModel(object):

    def __init__(self):
        self._class_no = None
        self._course_no = None
        self._inst_id = None
        self._node_ids = None
        self._rule_id = None
        self._semester_id = None
        self._teacher_employee_nos = None

    @property
    def class_no(self):
        return self._class_no

    @class_no.setter
    def class_no(self, value):
        self._class_no = value
    @property
    def course_no(self):
        return self._course_no

    @course_no.setter
    def course_no(self, value):
        self._course_no = value
    @property
    def inst_id(self):
        return self._inst_id

    @inst_id.setter
    def inst_id(self, value):
        self._inst_id = value
    @property
    def node_ids(self):
        return self._node_ids

    @node_ids.setter
    def node_ids(self, value):
        if isinstance(value, list):
            self._node_ids = list()
            for i in value:
                self._node_ids.append(i)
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
    def teacher_employee_nos(self):
        return self._teacher_employee_nos

    @teacher_employee_nos.setter
    def teacher_employee_nos(self, value):
        if isinstance(value, list):
            self._teacher_employee_nos = list()
            for i in value:
                self._teacher_employee_nos.append(i)


    def to_alipay_dict(self):
        params = dict()
        if self.class_no:
            if hasattr(self.class_no, 'to_alipay_dict'):
                params['class_no'] = self.class_no.to_alipay_dict()
            else:
                params['class_no'] = self.class_no
        if self.course_no:
            if hasattr(self.course_no, 'to_alipay_dict'):
                params['course_no'] = self.course_no.to_alipay_dict()
            else:
                params['course_no'] = self.course_no
        if self.inst_id:
            if hasattr(self.inst_id, 'to_alipay_dict'):
                params['inst_id'] = self.inst_id.to_alipay_dict()
            else:
                params['inst_id'] = self.inst_id
        if self.node_ids:
            if isinstance(self.node_ids, list):
                for i in range(0, len(self.node_ids)):
                    element = self.node_ids[i]
                    if hasattr(element, 'to_alipay_dict'):
                        self.node_ids[i] = element.to_alipay_dict()
            if hasattr(self.node_ids, 'to_alipay_dict'):
                params['node_ids'] = self.node_ids.to_alipay_dict()
            else:
                params['node_ids'] = self.node_ids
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
        if self.teacher_employee_nos:
            if isinstance(self.teacher_employee_nos, list):
                for i in range(0, len(self.teacher_employee_nos)):
                    element = self.teacher_employee_nos[i]
                    if hasattr(element, 'to_alipay_dict'):
                        self.teacher_employee_nos[i] = element.to_alipay_dict()
            if hasattr(self.teacher_employee_nos, 'to_alipay_dict'):
                params['teacher_employee_nos'] = self.teacher_employee_nos.to_alipay_dict()
            else:
                params['teacher_employee_nos'] = self.teacher_employee_nos
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AlipayCommerceEducateAcademicTeachingclassCreateModel()
        if 'class_no' in d:
            o.class_no = d['class_no']
        if 'course_no' in d:
            o.course_no = d['course_no']
        if 'inst_id' in d:
            o.inst_id = d['inst_id']
        if 'node_ids' in d:
            o.node_ids = d['node_ids']
        if 'rule_id' in d:
            o.rule_id = d['rule_id']
        if 'semester_id' in d:
            o.semester_id = d['semester_id']
        if 'teacher_employee_nos' in d:
            o.teacher_employee_nos = d['teacher_employee_nos']
        return o


