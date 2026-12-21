#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class AlipayTradeCreditFundloanNotifyModel(object):

    def __init__(self):
        self._ca_status = None
        self._check_desc = None
        self._company_id = None
        self._company_name = None
        self._company_user_status = None
        self._fail_reason = None
        self._phone = None
        self._project_name = None
        self._social_unified_code = None
        self._status = None

    @property
    def ca_status(self):
        return self._ca_status

    @ca_status.setter
    def ca_status(self, value):
        self._ca_status = value
    @property
    def check_desc(self):
        return self._check_desc

    @check_desc.setter
    def check_desc(self, value):
        self._check_desc = value
    @property
    def company_id(self):
        return self._company_id

    @company_id.setter
    def company_id(self, value):
        self._company_id = value
    @property
    def company_name(self):
        return self._company_name

    @company_name.setter
    def company_name(self, value):
        self._company_name = value
    @property
    def company_user_status(self):
        return self._company_user_status

    @company_user_status.setter
    def company_user_status(self, value):
        self._company_user_status = value
    @property
    def fail_reason(self):
        return self._fail_reason

    @fail_reason.setter
    def fail_reason(self, value):
        self._fail_reason = value
    @property
    def phone(self):
        return self._phone

    @phone.setter
    def phone(self, value):
        self._phone = value
    @property
    def project_name(self):
        return self._project_name

    @project_name.setter
    def project_name(self, value):
        self._project_name = value
    @property
    def social_unified_code(self):
        return self._social_unified_code

    @social_unified_code.setter
    def social_unified_code(self, value):
        self._social_unified_code = value
    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        self._status = value


    def to_alipay_dict(self):
        params = dict()
        if self.ca_status:
            if hasattr(self.ca_status, 'to_alipay_dict'):
                params['ca_status'] = self.ca_status.to_alipay_dict()
            else:
                params['ca_status'] = self.ca_status
        if self.check_desc:
            if hasattr(self.check_desc, 'to_alipay_dict'):
                params['check_desc'] = self.check_desc.to_alipay_dict()
            else:
                params['check_desc'] = self.check_desc
        if self.company_id:
            if hasattr(self.company_id, 'to_alipay_dict'):
                params['company_id'] = self.company_id.to_alipay_dict()
            else:
                params['company_id'] = self.company_id
        if self.company_name:
            if hasattr(self.company_name, 'to_alipay_dict'):
                params['company_name'] = self.company_name.to_alipay_dict()
            else:
                params['company_name'] = self.company_name
        if self.company_user_status:
            if hasattr(self.company_user_status, 'to_alipay_dict'):
                params['company_user_status'] = self.company_user_status.to_alipay_dict()
            else:
                params['company_user_status'] = self.company_user_status
        if self.fail_reason:
            if hasattr(self.fail_reason, 'to_alipay_dict'):
                params['fail_reason'] = self.fail_reason.to_alipay_dict()
            else:
                params['fail_reason'] = self.fail_reason
        if self.phone:
            if hasattr(self.phone, 'to_alipay_dict'):
                params['phone'] = self.phone.to_alipay_dict()
            else:
                params['phone'] = self.phone
        if self.project_name:
            if hasattr(self.project_name, 'to_alipay_dict'):
                params['project_name'] = self.project_name.to_alipay_dict()
            else:
                params['project_name'] = self.project_name
        if self.social_unified_code:
            if hasattr(self.social_unified_code, 'to_alipay_dict'):
                params['social_unified_code'] = self.social_unified_code.to_alipay_dict()
            else:
                params['social_unified_code'] = self.social_unified_code
        if self.status:
            if hasattr(self.status, 'to_alipay_dict'):
                params['status'] = self.status.to_alipay_dict()
            else:
                params['status'] = self.status
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AlipayTradeCreditFundloanNotifyModel()
        if 'ca_status' in d:
            o.ca_status = d['ca_status']
        if 'check_desc' in d:
            o.check_desc = d['check_desc']
        if 'company_id' in d:
            o.company_id = d['company_id']
        if 'company_name' in d:
            o.company_name = d['company_name']
        if 'company_user_status' in d:
            o.company_user_status = d['company_user_status']
        if 'fail_reason' in d:
            o.fail_reason = d['fail_reason']
        if 'phone' in d:
            o.phone = d['phone']
        if 'project_name' in d:
            o.project_name = d['project_name']
        if 'social_unified_code' in d:
            o.social_unified_code = d['social_unified_code']
        if 'status' in d:
            o.status = d['status']
        return o


