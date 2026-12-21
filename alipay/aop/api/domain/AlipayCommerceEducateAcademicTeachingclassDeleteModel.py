#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class AlipayCommerceEducateAcademicTeachingclassDeleteModel(object):

    def __init__(self):
        self._class_no = None
        self._inst_id = None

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
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AlipayCommerceEducateAcademicTeachingclassDeleteModel()
        if 'class_no' in d:
            o.class_no = d['class_no']
        if 'inst_id' in d:
            o.inst_id = d['inst_id']
        return o


