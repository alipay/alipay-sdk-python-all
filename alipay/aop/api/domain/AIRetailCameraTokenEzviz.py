#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class AIRetailCameraTokenEzviz(object):

    def __init__(self):
        self._access_token = None
        self._app_key = None

    @property
    def access_token(self):
        return self._access_token

    @access_token.setter
    def access_token(self, value):
        self._access_token = value
    @property
    def app_key(self):
        return self._app_key

    @app_key.setter
    def app_key(self, value):
        self._app_key = value


    def to_alipay_dict(self):
        params = dict()
        if self.access_token:
            if hasattr(self.access_token, 'to_alipay_dict'):
                params['access_token'] = self.access_token.to_alipay_dict()
            else:
                params['access_token'] = self.access_token
        if self.app_key:
            if hasattr(self.app_key, 'to_alipay_dict'):
                params['app_key'] = self.app_key.to_alipay_dict()
            else:
                params['app_key'] = self.app_key
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AIRetailCameraTokenEzviz()
        if 'access_token' in d:
            o.access_token = d['access_token']
        if 'app_key' in d:
            o.app_key = d['app_key']
        return o


