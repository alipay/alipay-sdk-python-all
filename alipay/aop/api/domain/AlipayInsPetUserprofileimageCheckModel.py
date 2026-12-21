#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *
from alipay.aop.api.domain.InsPetPicDataReq import InsPetPicDataReq


class AlipayInsPetUserprofileimageCheckModel(object):

    def __init__(self):
        self._open_id = None
        self._pet_pic = None
        self._pet_type = None
        self._user_id = None

    @property
    def open_id(self):
        return self._open_id

    @open_id.setter
    def open_id(self, value):
        self._open_id = value
    @property
    def pet_pic(self):
        return self._pet_pic

    @pet_pic.setter
    def pet_pic(self, value):
        if isinstance(value, InsPetPicDataReq):
            self._pet_pic = value
        else:
            self._pet_pic = InsPetPicDataReq.from_alipay_dict(value)
    @property
    def pet_type(self):
        return self._pet_type

    @pet_type.setter
    def pet_type(self, value):
        self._pet_type = value
    @property
    def user_id(self):
        return self._user_id

    @user_id.setter
    def user_id(self, value):
        self._user_id = value


    def to_alipay_dict(self):
        params = dict()
        if self.open_id:
            if hasattr(self.open_id, 'to_alipay_dict'):
                params['open_id'] = self.open_id.to_alipay_dict()
            else:
                params['open_id'] = self.open_id
        if self.pet_pic:
            if hasattr(self.pet_pic, 'to_alipay_dict'):
                params['pet_pic'] = self.pet_pic.to_alipay_dict()
            else:
                params['pet_pic'] = self.pet_pic
        if self.pet_type:
            if hasattr(self.pet_type, 'to_alipay_dict'):
                params['pet_type'] = self.pet_type.to_alipay_dict()
            else:
                params['pet_type'] = self.pet_type
        if self.user_id:
            if hasattr(self.user_id, 'to_alipay_dict'):
                params['user_id'] = self.user_id.to_alipay_dict()
            else:
                params['user_id'] = self.user_id
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AlipayInsPetUserprofileimageCheckModel()
        if 'open_id' in d:
            o.open_id = d['open_id']
        if 'pet_pic' in d:
            o.pet_pic = d['pet_pic']
        if 'pet_type' in d:
            o.pet_type = d['pet_type']
        if 'user_id' in d:
            o.user_id = d['user_id']
        return o


