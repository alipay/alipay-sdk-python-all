#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class AlipayCommerceEducateAcademicEnrollmentBatchcreateModel(object):

    def __init__(self):
        self._class_no = None
        self._inst_id = None
        self._student_employee_nos = None

    @property
    def class_no(self):
        return self._class_no

    @class_no.setter
    def class_no(self, value):
        self._class_no = value
    @property
    def inst_id(self):
        return self._inst_id

    @inst_id.setter
    def inst_id(self, value):
        self._inst_id = value
    @property
    def student_employee_nos(self):
        return self._student_employee_nos

    @student_employee_nos.setter
    def student_employee_nos(self, value):
        if isinstance(value, list):
            self._student_employee_nos = list()
            for i in value:
                self._student_employee_nos.append(i)


    def to_alipay_dict(self):
        params = dict()
        if self.class_no:
            if hasattr(self.class_no, 'to_alipay_dict'):
                params['class_no'] = self.class_no.to_alipay_dict()
            else:
                params['class_no'] = self.class_no
        if self.inst_id:
            if hasattr(self.inst_id, 'to_alipay_dict'):
                params['inst_id'] = self.inst_id.to_alipay_dict()
            else:
                params['inst_id'] = self.inst_id
        if self.student_employee_nos:
            if isinstance(self.student_employee_nos, list):
                for i in range(0, len(self.student_employee_nos)):
                    element = self.student_employee_nos[i]
                    if hasattr(element, 'to_alipay_dict'):
                        self.student_employee_nos[i] = element.to_alipay_dict()
            if hasattr(self.student_employee_nos, 'to_alipay_dict'):
                params['student_employee_nos'] = self.student_employee_nos.to_alipay_dict()
            else:
                params['student_employee_nos'] = self.student_employee_nos
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AlipayCommerceEducateAcademicEnrollmentBatchcreateModel()
        if 'class_no' in d:
            o.class_no = d['class_no']
        if 'inst_id' in d:
            o.inst_id = d['inst_id']
        if 'student_employee_nos' in d:
            o.student_employee_nos = d['student_employee_nos']
        return o


