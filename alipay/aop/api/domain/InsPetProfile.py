#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *
from alipay.aop.api.domain.InsPetPicDataRsp import InsPetPicDataRsp


class InsPetProfile(object):

    def __init__(self):
        self._pet_id = None
        self._pet_nick = None
        self._pet_pic_list = None

    @property
    def pet_id(self):
        return self._pet_id

    @pet_id.setter
    def pet_id(self, value):
        self._pet_id = value
    @property
    def pet_nick(self):
        return self._pet_nick

    @pet_nick.setter
    def pet_nick(self, value):
        self._pet_nick = value
    @property
    def pet_pic_list(self):
        return self._pet_pic_list

    @pet_pic_list.setter
    def pet_pic_list(self, value):
        if isinstance(value, list):
            self._pet_pic_list = list()
            for i in value:
                if isinstance(i, InsPetPicDataRsp):
                    self._pet_pic_list.append(i)
                else:
                    self._pet_pic_list.append(InsPetPicDataRsp.from_alipay_dict(i))


    def to_alipay_dict(self):
        params = dict()
        if self.pet_id:
            if hasattr(self.pet_id, 'to_alipay_dict'):
                params['pet_id'] = self.pet_id.to_alipay_dict()
            else:
                params['pet_id'] = self.pet_id
        if self.pet_nick:
            if hasattr(self.pet_nick, 'to_alipay_dict'):
                params['pet_nick'] = self.pet_nick.to_alipay_dict()
            else:
                params['pet_nick'] = self.pet_nick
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
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = InsPetProfile()
        if 'pet_id' in d:
            o.pet_id = d['pet_id']
        if 'pet_nick' in d:
            o.pet_nick = d['pet_nick']
        if 'pet_pic_list' in d:
            o.pet_pic_list = d['pet_pic_list']
        return o


