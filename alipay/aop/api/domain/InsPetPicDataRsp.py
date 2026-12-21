#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class InsPetPicDataRsp(object):

    def __init__(self):
        self._file_url = None
        self._image_type = None

    @property
    def file_url(self):
        return self._file_url

    @file_url.setter
    def file_url(self, value):
        self._file_url = value
    @property
    def image_type(self):
        return self._image_type

    @image_type.setter
    def image_type(self, value):
        self._image_type = value


    def to_alipay_dict(self):
        params = dict()
        if self.file_url:
            if hasattr(self.file_url, 'to_alipay_dict'):
                params['file_url'] = self.file_url.to_alipay_dict()
            else:
                params['file_url'] = self.file_url
        if self.image_type:
            if hasattr(self.image_type, 'to_alipay_dict'):
                params['image_type'] = self.image_type.to_alipay_dict()
            else:
                params['image_type'] = self.image_type
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = InsPetPicDataRsp()
        if 'file_url' in d:
            o.file_url = d['file_url']
        if 'image_type' in d:
            o.image_type = d['image_type']
        return o


