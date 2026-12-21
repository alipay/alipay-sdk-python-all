#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class InsEmployee(object):

    def __init__(self):
        self._cert_name = None
        self._cert_no = None
        self._cert_type = None
        self._job = None
        self._job_code = None
        self._job_level = None
        self._out_employee_biz_no = None
        self._out_employee_id = None
        self._phone = None
        self._position_level_one = None
        self._position_level_three = None
        self._position_level_two = None

    @property
    def cert_name(self):
        return self._cert_name

    @cert_name.setter
    def cert_name(self, value):
        self._cert_name = value
    @property
    def cert_no(self):
        return self._cert_no

    @cert_no.setter
    def cert_no(self, value):
        self._cert_no = value
    @property
    def cert_type(self):
        return self._cert_type

    @cert_type.setter
    def cert_type(self, value):
        self._cert_type = value
    @property
    def job(self):
        return self._job

    @job.setter
    def job(self, value):
        self._job = value
    @property
    def job_code(self):
        return self._job_code

    @job_code.setter
    def job_code(self, value):
        self._job_code = value
    @property
    def job_level(self):
        return self._job_level

    @job_level.setter
    def job_level(self, value):
        self._job_level = value
    @property
    def out_employee_biz_no(self):
        return self._out_employee_biz_no

    @out_employee_biz_no.setter
    def out_employee_biz_no(self, value):
        self._out_employee_biz_no = value
    @property
    def out_employee_id(self):
        return self._out_employee_id

    @out_employee_id.setter
    def out_employee_id(self, value):
        self._out_employee_id = value
    @property
    def phone(self):
        return self._phone

    @phone.setter
    def phone(self, value):
        self._phone = value
    @property
    def position_level_one(self):
        return self._position_level_one

    @position_level_one.setter
    def position_level_one(self, value):
        self._position_level_one = value
    @property
    def position_level_three(self):
        return self._position_level_three

    @position_level_three.setter
    def position_level_three(self, value):
        self._position_level_three = value
    @property
    def position_level_two(self):
        return self._position_level_two

    @position_level_two.setter
    def position_level_two(self, value):
        self._position_level_two = value


    def to_alipay_dict(self):
        params = dict()
        if self.cert_name:
            if hasattr(self.cert_name, 'to_alipay_dict'):
                params['cert_name'] = self.cert_name.to_alipay_dict()
            else:
                params['cert_name'] = self.cert_name
        if self.cert_no:
            if hasattr(self.cert_no, 'to_alipay_dict'):
                params['cert_no'] = self.cert_no.to_alipay_dict()
            else:
                params['cert_no'] = self.cert_no
        if self.cert_type:
            if hasattr(self.cert_type, 'to_alipay_dict'):
                params['cert_type'] = self.cert_type.to_alipay_dict()
            else:
                params['cert_type'] = self.cert_type
        if self.job:
            if hasattr(self.job, 'to_alipay_dict'):
                params['job'] = self.job.to_alipay_dict()
            else:
                params['job'] = self.job
        if self.job_code:
            if hasattr(self.job_code, 'to_alipay_dict'):
                params['job_code'] = self.job_code.to_alipay_dict()
            else:
                params['job_code'] = self.job_code
        if self.job_level:
            if hasattr(self.job_level, 'to_alipay_dict'):
                params['job_level'] = self.job_level.to_alipay_dict()
            else:
                params['job_level'] = self.job_level
        if self.out_employee_biz_no:
            if hasattr(self.out_employee_biz_no, 'to_alipay_dict'):
                params['out_employee_biz_no'] = self.out_employee_biz_no.to_alipay_dict()
            else:
                params['out_employee_biz_no'] = self.out_employee_biz_no
        if self.out_employee_id:
            if hasattr(self.out_employee_id, 'to_alipay_dict'):
                params['out_employee_id'] = self.out_employee_id.to_alipay_dict()
            else:
                params['out_employee_id'] = self.out_employee_id
        if self.phone:
            if hasattr(self.phone, 'to_alipay_dict'):
                params['phone'] = self.phone.to_alipay_dict()
            else:
                params['phone'] = self.phone
        if self.position_level_one:
            if hasattr(self.position_level_one, 'to_alipay_dict'):
                params['position_level_one'] = self.position_level_one.to_alipay_dict()
            else:
                params['position_level_one'] = self.position_level_one
        if self.position_level_three:
            if hasattr(self.position_level_three, 'to_alipay_dict'):
                params['position_level_three'] = self.position_level_three.to_alipay_dict()
            else:
                params['position_level_three'] = self.position_level_three
        if self.position_level_two:
            if hasattr(self.position_level_two, 'to_alipay_dict'):
                params['position_level_two'] = self.position_level_two.to_alipay_dict()
            else:
                params['position_level_two'] = self.position_level_two
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = InsEmployee()
        if 'cert_name' in d:
            o.cert_name = d['cert_name']
        if 'cert_no' in d:
            o.cert_no = d['cert_no']
        if 'cert_type' in d:
            o.cert_type = d['cert_type']
        if 'job' in d:
            o.job = d['job']
        if 'job_code' in d:
            o.job_code = d['job_code']
        if 'job_level' in d:
            o.job_level = d['job_level']
        if 'out_employee_biz_no' in d:
            o.out_employee_biz_no = d['out_employee_biz_no']
        if 'out_employee_id' in d:
            o.out_employee_id = d['out_employee_id']
        if 'phone' in d:
            o.phone = d['phone']
        if 'position_level_one' in d:
            o.position_level_one = d['position_level_one']
        if 'position_level_three' in d:
            o.position_level_three = d['position_level_three']
        if 'position_level_two' in d:
            o.position_level_two = d['position_level_two']
        return o


