#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class SubsidyActivityInfo(object):

    def __init__(self):
        self._actid = None
        self._activepatient = None
        self._afu_id = None
        self._amount = None
        self._applytime = None
        self._audittime = None
        self._doctor_id = None
        self._doctor_name = None
        self._endtime = None
        self._first_login_tag = None
        self._first_login_time = None
        self._is_select_smallb = None
        self._newsigninpatient = None
        self._patient_id = None
        self._patient_name = None
        self._payingpatient = None
        self._sigin_ctime = None
        self._signin_id = None
        self._smallb_id = None
        self._space_id = None

    @property
    def actid(self):
        return self._actid

    @actid.setter
    def actid(self, value):
        self._actid = value
    @property
    def activepatient(self):
        return self._activepatient

    @activepatient.setter
    def activepatient(self, value):
        self._activepatient = value
    @property
    def afu_id(self):
        return self._afu_id

    @afu_id.setter
    def afu_id(self, value):
        self._afu_id = value
    @property
    def amount(self):
        return self._amount

    @amount.setter
    def amount(self, value):
        self._amount = value
    @property
    def applytime(self):
        return self._applytime

    @applytime.setter
    def applytime(self, value):
        self._applytime = value
    @property
    def audittime(self):
        return self._audittime

    @audittime.setter
    def audittime(self, value):
        self._audittime = value
    @property
    def doctor_id(self):
        return self._doctor_id

    @doctor_id.setter
    def doctor_id(self, value):
        self._doctor_id = value
    @property
    def doctor_name(self):
        return self._doctor_name

    @doctor_name.setter
    def doctor_name(self, value):
        self._doctor_name = value
    @property
    def endtime(self):
        return self._endtime

    @endtime.setter
    def endtime(self, value):
        self._endtime = value
    @property
    def first_login_tag(self):
        return self._first_login_tag

    @first_login_tag.setter
    def first_login_tag(self, value):
        self._first_login_tag = value
    @property
    def first_login_time(self):
        return self._first_login_time

    @first_login_time.setter
    def first_login_time(self, value):
        self._first_login_time = value
    @property
    def is_select_smallb(self):
        return self._is_select_smallb

    @is_select_smallb.setter
    def is_select_smallb(self, value):
        self._is_select_smallb = value
    @property
    def newsigninpatient(self):
        return self._newsigninpatient

    @newsigninpatient.setter
    def newsigninpatient(self, value):
        self._newsigninpatient = value
    @property
    def patient_id(self):
        return self._patient_id

    @patient_id.setter
    def patient_id(self, value):
        self._patient_id = value
    @property
    def patient_name(self):
        return self._patient_name

    @patient_name.setter
    def patient_name(self, value):
        self._patient_name = value
    @property
    def payingpatient(self):
        return self._payingpatient

    @payingpatient.setter
    def payingpatient(self, value):
        self._payingpatient = value
    @property
    def sigin_ctime(self):
        return self._sigin_ctime

    @sigin_ctime.setter
    def sigin_ctime(self, value):
        self._sigin_ctime = value
    @property
    def signin_id(self):
        return self._signin_id

    @signin_id.setter
    def signin_id(self, value):
        self._signin_id = value
    @property
    def smallb_id(self):
        return self._smallb_id

    @smallb_id.setter
    def smallb_id(self, value):
        self._smallb_id = value
    @property
    def space_id(self):
        return self._space_id

    @space_id.setter
    def space_id(self, value):
        self._space_id = value


    def to_alipay_dict(self):
        params = dict()
        if self.actid:
            if hasattr(self.actid, 'to_alipay_dict'):
                params['actid'] = self.actid.to_alipay_dict()
            else:
                params['actid'] = self.actid
        if self.activepatient:
            if hasattr(self.activepatient, 'to_alipay_dict'):
                params['activepatient'] = self.activepatient.to_alipay_dict()
            else:
                params['activepatient'] = self.activepatient
        if self.afu_id:
            if hasattr(self.afu_id, 'to_alipay_dict'):
                params['afu_id'] = self.afu_id.to_alipay_dict()
            else:
                params['afu_id'] = self.afu_id
        if self.amount:
            if hasattr(self.amount, 'to_alipay_dict'):
                params['amount'] = self.amount.to_alipay_dict()
            else:
                params['amount'] = self.amount
        if self.applytime:
            if hasattr(self.applytime, 'to_alipay_dict'):
                params['applytime'] = self.applytime.to_alipay_dict()
            else:
                params['applytime'] = self.applytime
        if self.audittime:
            if hasattr(self.audittime, 'to_alipay_dict'):
                params['audittime'] = self.audittime.to_alipay_dict()
            else:
                params['audittime'] = self.audittime
        if self.doctor_id:
            if hasattr(self.doctor_id, 'to_alipay_dict'):
                params['doctor_id'] = self.doctor_id.to_alipay_dict()
            else:
                params['doctor_id'] = self.doctor_id
        if self.doctor_name:
            if hasattr(self.doctor_name, 'to_alipay_dict'):
                params['doctor_name'] = self.doctor_name.to_alipay_dict()
            else:
                params['doctor_name'] = self.doctor_name
        if self.endtime:
            if hasattr(self.endtime, 'to_alipay_dict'):
                params['endtime'] = self.endtime.to_alipay_dict()
            else:
                params['endtime'] = self.endtime
        if self.first_login_tag:
            if hasattr(self.first_login_tag, 'to_alipay_dict'):
                params['first_login_tag'] = self.first_login_tag.to_alipay_dict()
            else:
                params['first_login_tag'] = self.first_login_tag
        if self.first_login_time:
            if hasattr(self.first_login_time, 'to_alipay_dict'):
                params['first_login_time'] = self.first_login_time.to_alipay_dict()
            else:
                params['first_login_time'] = self.first_login_time
        if self.is_select_smallb:
            if hasattr(self.is_select_smallb, 'to_alipay_dict'):
                params['is_select_smallb'] = self.is_select_smallb.to_alipay_dict()
            else:
                params['is_select_smallb'] = self.is_select_smallb
        if self.newsigninpatient:
            if hasattr(self.newsigninpatient, 'to_alipay_dict'):
                params['newsigninpatient'] = self.newsigninpatient.to_alipay_dict()
            else:
                params['newsigninpatient'] = self.newsigninpatient
        if self.patient_id:
            if hasattr(self.patient_id, 'to_alipay_dict'):
                params['patient_id'] = self.patient_id.to_alipay_dict()
            else:
                params['patient_id'] = self.patient_id
        if self.patient_name:
            if hasattr(self.patient_name, 'to_alipay_dict'):
                params['patient_name'] = self.patient_name.to_alipay_dict()
            else:
                params['patient_name'] = self.patient_name
        if self.payingpatient:
            if hasattr(self.payingpatient, 'to_alipay_dict'):
                params['payingpatient'] = self.payingpatient.to_alipay_dict()
            else:
                params['payingpatient'] = self.payingpatient
        if self.sigin_ctime:
            if hasattr(self.sigin_ctime, 'to_alipay_dict'):
                params['sigin_ctime'] = self.sigin_ctime.to_alipay_dict()
            else:
                params['sigin_ctime'] = self.sigin_ctime
        if self.signin_id:
            if hasattr(self.signin_id, 'to_alipay_dict'):
                params['signin_id'] = self.signin_id.to_alipay_dict()
            else:
                params['signin_id'] = self.signin_id
        if self.smallb_id:
            if hasattr(self.smallb_id, 'to_alipay_dict'):
                params['smallb_id'] = self.smallb_id.to_alipay_dict()
            else:
                params['smallb_id'] = self.smallb_id
        if self.space_id:
            if hasattr(self.space_id, 'to_alipay_dict'):
                params['space_id'] = self.space_id.to_alipay_dict()
            else:
                params['space_id'] = self.space_id
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = SubsidyActivityInfo()
        if 'actid' in d:
            o.actid = d['actid']
        if 'activepatient' in d:
            o.activepatient = d['activepatient']
        if 'afu_id' in d:
            o.afu_id = d['afu_id']
        if 'amount' in d:
            o.amount = d['amount']
        if 'applytime' in d:
            o.applytime = d['applytime']
        if 'audittime' in d:
            o.audittime = d['audittime']
        if 'doctor_id' in d:
            o.doctor_id = d['doctor_id']
        if 'doctor_name' in d:
            o.doctor_name = d['doctor_name']
        if 'endtime' in d:
            o.endtime = d['endtime']
        if 'first_login_tag' in d:
            o.first_login_tag = d['first_login_tag']
        if 'first_login_time' in d:
            o.first_login_time = d['first_login_time']
        if 'is_select_smallb' in d:
            o.is_select_smallb = d['is_select_smallb']
        if 'newsigninpatient' in d:
            o.newsigninpatient = d['newsigninpatient']
        if 'patient_id' in d:
            o.patient_id = d['patient_id']
        if 'patient_name' in d:
            o.patient_name = d['patient_name']
        if 'payingpatient' in d:
            o.payingpatient = d['payingpatient']
        if 'sigin_ctime' in d:
            o.sigin_ctime = d['sigin_ctime']
        if 'signin_id' in d:
            o.signin_id = d['signin_id']
        if 'smallb_id' in d:
            o.smallb_id = d['smallb_id']
        if 'space_id' in d:
            o.space_id = d['space_id']
        return o


