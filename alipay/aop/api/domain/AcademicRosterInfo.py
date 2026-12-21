#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class AcademicRosterInfo(object):

    def __init__(self):
        self._roster_employee_no = None
        self._roster_name = None

    @property
    def roster_employee_no(self):
        return self._roster_employee_no

    @roster_employee_no.setter
    def roster_employee_no(self, value):
        self._roster_employee_no = value
    @property
    def roster_name(self):
        return self._roster_name

    @roster_name.setter
    def roster_name(self, value):
        self._roster_name = value


    def to_alipay_dict(self):
        params = dict()
        if self.roster_employee_no:
            if hasattr(self.roster_employee_no, 'to_alipay_dict'):
                params['roster_employee_no'] = self.roster_employee_no.to_alipay_dict()
            else:
                params['roster_employee_no'] = self.roster_employee_no
        if self.roster_name:
            if hasattr(self.roster_name, 'to_alipay_dict'):
                params['roster_name'] = self.roster_name.to_alipay_dict()
            else:
                params['roster_name'] = self.roster_name
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AcademicRosterInfo()
        if 'roster_employee_no' in d:
            o.roster_employee_no = d['roster_employee_no']
        if 'roster_name' in d:
            o.roster_name = d['roster_name']
        return o


