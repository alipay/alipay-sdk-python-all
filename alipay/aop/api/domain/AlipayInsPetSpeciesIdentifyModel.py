#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *
from alipay.aop.api.domain.InsPetPicDataReq import InsPetPicDataReq


class AlipayInsPetSpeciesIdentifyModel(object):

    def __init__(self):
        self._open_id = None
        self._pet_pic_list = None
        self._pet_type = None
        self._user_id = None

    @property
    def open_id(self):
        return self._open_id

    @open_id.setter
    def open_id(self, value):
        self._open_id = value
    @property
    def pet_pic_list(self):
        return self._pet_pic_list

    @pet_pic_list.setter
    def pet_pic_list(self, value):
        if isinstance(value, list):
            self._pet_pic_list = list()
            for i in value:
                if isinstance(i, InsPetPicDataReq):
                    self._pet_pic_list.append(i)
                else:
                    self._pet_pic_list.append(InsPetPicDataReq.from_alipay_dict(i))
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
        if self.pet_pic_list:
            if isinstance(self.pet_pic_list, list):
                for i in range(0, len(self.pet_pic_list)):
                    element = self.pet_pic_list[i]
                    if hasattr(element, 'to_alipay_dict'):
                        self.pet_pic_list[i] = element.to_alipay_dict()
            if hasattr(self.pet_pic_list, 'to_alipay_dict'):
                params['pet_pic_list'] = self.pet_pic_list.to_alipay_dict()
            else:
                params['pet_pic_list'] = self.pet_pic_list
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
        o = AlipayInsPetSpeciesIdentifyModel()
        if 'open_id' in d:
            o.open_id = d['open_id']
        if 'pet_pic_list' in d:
            o.pet_pic_list = d['pet_pic_list']
        if 'pet_type' in d:
            o.pet_type = d['pet_type']
        if 'user_id' in d:
            o.user_id = d['user_id']
        return o


