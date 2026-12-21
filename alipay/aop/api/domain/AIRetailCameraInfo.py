#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class AIRetailCameraInfo(object):

    def __init__(self):
        self._camera_id = None
        self._camera_name = None
        self._camera_password = None
        self._camera_type = None
        self._codec_type = None
        self._ip = None
        self._main = None

    @property
    def camera_id(self):
        return self._camera_id

    @camera_id.setter
    def camera_id(self, value):
        self._camera_id = value
    @property
    def camera_name(self):
        return self._camera_name

    @camera_name.setter
    def camera_name(self, value):
        self._camera_name = value
    @property
    def camera_password(self):
        return self._camera_password

    @camera_password.setter
    def camera_password(self, value):
        self._camera_password = value
    @property
    def camera_type(self):
        return self._camera_type

    @camera_type.setter
    def camera_type(self, value):
        self._camera_type = value
    @property
    def codec_type(self):
        return self._codec_type

    @codec_type.setter
    def codec_type(self, value):
        self._codec_type = value
    @property
    def ip(self):
        return self._ip

    @ip.setter
    def ip(self, value):
        self._ip = value
    @property
    def main(self):
        return self._main

    @main.setter
    def main(self, value):
        self._main = value


    def to_alipay_dict(self):
        params = dict()
        if self.camera_id:
            if hasattr(self.camera_id, 'to_alipay_dict'):
                params['camera_id'] = self.camera_id.to_alipay_dict()
            else:
                params['camera_id'] = self.camera_id
        if self.camera_name:
            if hasattr(self.camera_name, 'to_alipay_dict'):
                params['camera_name'] = self.camera_name.to_alipay_dict()
            else:
                params['camera_name'] = self.camera_name
        if self.camera_password:
            if hasattr(self.camera_password, 'to_alipay_dict'):
                params['camera_password'] = self.camera_password.to_alipay_dict()
            else:
                params['camera_password'] = self.camera_password
        if self.camera_type:
            if hasattr(self.camera_type, 'to_alipay_dict'):
                params['camera_type'] = self.camera_type.to_alipay_dict()
            else:
                params['camera_type'] = self.camera_type
        if self.codec_type:
            if hasattr(self.codec_type, 'to_alipay_dict'):
                params['codec_type'] = self.codec_type.to_alipay_dict()
            else:
                params['codec_type'] = self.codec_type
        if self.ip:
            if hasattr(self.ip, 'to_alipay_dict'):
                params['ip'] = self.ip.to_alipay_dict()
            else:
                params['ip'] = self.ip
        if self.main:
            if hasattr(self.main, 'to_alipay_dict'):
                params['main'] = self.main.to_alipay_dict()
            else:
                params['main'] = self.main
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AIRetailCameraInfo()
        if 'camera_id' in d:
            o.camera_id = d['camera_id']
        if 'camera_name' in d:
            o.camera_name = d['camera_name']
        if 'camera_password' in d:
            o.camera_password = d['camera_password']
        if 'camera_type' in d:
            o.camera_type = d['camera_type']
        if 'codec_type' in d:
            o.codec_type = d['codec_type']
        if 'ip' in d:
            o.ip = d['ip']
        if 'main' in d:
            o.main = d['main']
        return o


