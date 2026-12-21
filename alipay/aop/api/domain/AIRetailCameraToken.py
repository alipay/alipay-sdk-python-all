#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *
from alipay.aop.api.domain.AIRetailCameraTokenEzviz import AIRetailCameraTokenEzviz
from alipay.aop.api.domain.AIRetailCameraTokenTplink import AIRetailCameraTokenTplink


class AIRetailCameraToken(object):

    def __init__(self):
        self._ezviz = None
        self._tplink = None

    @property
    def ezviz(self):
        return self._ezviz

    @ezviz.setter
    def ezviz(self, value):
        if isinstance(value, AIRetailCameraTokenEzviz):
            self._ezviz = value
        else:
            self._ezviz = AIRetailCameraTokenEzviz.from_alipay_dict(value)
    @property
    def tplink(self):
        return self._tplink

    @tplink.setter
    def tplink(self, value):
        if isinstance(value, AIRetailCameraTokenTplink):
            self._tplink = value
        else:
            self._tplink = AIRetailCameraTokenTplink.from_alipay_dict(value)


    def to_alipay_dict(self):
        params = dict()
        if self.ezviz:
            if hasattr(self.ezviz, 'to_alipay_dict'):
                params['ezviz'] = self.ezviz.to_alipay_dict()
            else:
                params['ezviz'] = self.ezviz
        if self.tplink:
            if hasattr(self.tplink, 'to_alipay_dict'):
                params['tplink'] = self.tplink.to_alipay_dict()
            else:
                params['tplink'] = self.tplink
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AIRetailCameraToken()
        if 'ezviz' in d:
            o.ezviz = d['ezviz']
        if 'tplink' in d:
            o.tplink = d['tplink']
        return o


