#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class BeneficiaryUserInfo(object):

    def __init__(self):
        self._user_birthday = None
        self._user_name = None
        self._user_phone_no = None
        self._user_relation = None
        self._user_sex = None

    @property
    def user_birthday(self):
        return self._user_birthday

    @user_birthday.setter
    def user_birthday(self, value):
        self._user_birthday = value
    @property
    def user_name(self):
        return self._user_name

    @user_name.setter
    def user_name(self, value):
        self._user_name = value
    @property
    def user_phone_no(self):
        return self._user_phone_no

    @user_phone_no.setter
    def user_phone_no(self, value):
        self._user_phone_no = value
    @property
    def user_relation(self):
        return self._user_relation

    @user_relation.setter
    def user_relation(self, value):
        self._user_relation = value
    @property
    def user_sex(self):
        return self._user_sex

    @user_sex.setter
    def user_sex(self, value):
        self._user_sex = value


    def to_alipay_dict(self):
        params = dict()
        if self.user_birthday:
            if hasattr(self.user_birthday, 'to_alipay_dict'):
                params['user_birthday'] = self.user_birthday.to_alipay_dict()
            else:
                params['user_birthday'] = self.user_birthday
        if self.user_name:
            if hasattr(self.user_name, 'to_alipay_dict'):
                params['user_name'] = self.user_name.to_alipay_dict()
            else:
                params['user_name'] = self.user_name
        if self.user_phone_no:
            if hasattr(self.user_phone_no, 'to_alipay_dict'):
                params['user_phone_no'] = self.user_phone_no.to_alipay_dict()
            else:
                params['user_phone_no'] = self.user_phone_no
        if self.user_relation:
            if hasattr(self.user_relation, 'to_alipay_dict'):
                params['user_relation'] = self.user_relation.to_alipay_dict()
            else:
                params['user_relation'] = self.user_relation
        if self.user_sex:
            if hasattr(self.user_sex, 'to_alipay_dict'):
                params['user_sex'] = self.user_sex.to_alipay_dict()
            else:
                params['user_sex'] = self.user_sex
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = BeneficiaryUserInfo()
        if 'user_birthday' in d:
            o.user_birthday = d['user_birthday']
        if 'user_name' in d:
            o.user_name = d['user_name']
        if 'user_phone_no' in d:
            o.user_phone_no = d['user_phone_no']
        if 'user_relation' in d:
            o.user_relation = d['user_relation']
        if 'user_sex' in d:
            o.user_sex = d['user_sex']
        return o


