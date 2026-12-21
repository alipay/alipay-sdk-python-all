#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *
from alipay.aop.api.domain.CareerOpenBaseBrandRecruitmentLeadInfo import CareerOpenBaseBrandRecruitmentLeadInfo


class CareerOpenBaseBrandRecruitmentApplyInfo(object):

    def __init__(self):
        self._apply_id = None
        self._apply_time = None
        self._birthdate = None
        self._biz_no = None
        self._gender = None
        self._lead_list = None
        self._mobile = None
        self._user_name = None

    @property
    def apply_id(self):
        return self._apply_id

    @apply_id.setter
    def apply_id(self, value):
        self._apply_id = value
    @property
    def apply_time(self):
        return self._apply_time

    @apply_time.setter
    def apply_time(self, value):
        self._apply_time = value
    @property
    def birthdate(self):
        return self._birthdate

    @birthdate.setter
    def birthdate(self, value):
        self._birthdate = value
    @property
    def biz_no(self):
        return self._biz_no

    @biz_no.setter
    def biz_no(self, value):
        self._biz_no = value
    @property
    def gender(self):
        return self._gender

    @gender.setter
    def gender(self, value):
        self._gender = value
    @property
    def lead_list(self):
        return self._lead_list

    @lead_list.setter
    def lead_list(self, value):
        if isinstance(value, list):
            self._lead_list = list()
            for i in value:
                if isinstance(i, CareerOpenBaseBrandRecruitmentLeadInfo):
                    self._lead_list.append(i)
                else:
                    self._lead_list.append(CareerOpenBaseBrandRecruitmentLeadInfo.from_alipay_dict(i))
    @property
    def mobile(self):
        return self._mobile

    @mobile.setter
    def mobile(self, value):
        self._mobile = value
    @property
    def user_name(self):
        return self._user_name

    @user_name.setter
    def user_name(self, value):
        self._user_name = value


    def to_alipay_dict(self):
        params = dict()
        if self.apply_id:
            if hasattr(self.apply_id, 'to_alipay_dict'):
                params['apply_id'] = self.apply_id.to_alipay_dict()
            else:
                params['apply_id'] = self.apply_id
        if self.apply_time:
            if hasattr(self.apply_time, 'to_alipay_dict'):
                params['apply_time'] = self.apply_time.to_alipay_dict()
            else:
                params['apply_time'] = self.apply_time
        if self.birthdate:
            if hasattr(self.birthdate, 'to_alipay_dict'):
                params['birthdate'] = self.birthdate.to_alipay_dict()
            else:
                params['birthdate'] = self.birthdate
        if self.biz_no:
            if hasattr(self.biz_no, 'to_alipay_dict'):
                params['biz_no'] = self.biz_no.to_alipay_dict()
            else:
                params['biz_no'] = self.biz_no
        if self.gender:
            if hasattr(self.gender, 'to_alipay_dict'):
                params['gender'] = self.gender.to_alipay_dict()
            else:
                params['gender'] = self.gender
        if self.lead_list:
            if isinstance(self.lead_list, list):
                for i in range(0, len(self.lead_list)):
                    element = self.lead_list[i]
                    if hasattr(element, 'to_alipay_dict'):
                        self.lead_list[i] = element.to_alipay_dict()
            if hasattr(self.lead_list, 'to_alipay_dict'):
                params['lead_list'] = self.lead_list.to_alipay_dict()
            else:
                params['lead_list'] = self.lead_list
        if self.mobile:
            if hasattr(self.mobile, 'to_alipay_dict'):
                params['mobile'] = self.mobile.to_alipay_dict()
            else:
                params['mobile'] = self.mobile
        if self.user_name:
            if hasattr(self.user_name, 'to_alipay_dict'):
                params['user_name'] = self.user_name.to_alipay_dict()
            else:
                params['user_name'] = self.user_name
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = CareerOpenBaseBrandRecruitmentApplyInfo()
        if 'apply_id' in d:
            o.apply_id = d['apply_id']
        if 'apply_time' in d:
            o.apply_time = d['apply_time']
        if 'birthdate' in d:
            o.birthdate = d['birthdate']
        if 'biz_no' in d:
            o.biz_no = d['biz_no']
        if 'gender' in d:
            o.gender = d['gender']
        if 'lead_list' in d:
            o.lead_list = d['lead_list']
        if 'mobile' in d:
            o.mobile = d['mobile']
        if 'user_name' in d:
            o.user_name = d['user_name']
        return o


