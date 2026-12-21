#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class FxiaokeTenderAttachment(object):

    def __init__(self):
        self._byte_size = None
        self._file_name = None
        self._source_attachment_id = None
        self._source_download_url = None

    @property
    def byte_size(self):
        return self._byte_size

    @byte_size.setter
    def byte_size(self, value):
        self._byte_size = value
    @property
    def file_name(self):
        return self._file_name

    @file_name.setter
    def file_name(self, value):
        self._file_name = value
    @property
    def source_attachment_id(self):
        return self._source_attachment_id

    @source_attachment_id.setter
    def source_attachment_id(self, value):
        self._source_attachment_id = value
    @property
    def source_download_url(self):
        return self._source_download_url

    @source_download_url.setter
    def source_download_url(self, value):
        self._source_download_url = value


    def to_alipay_dict(self):
        params = dict()
        if self.byte_size:
            if hasattr(self.byte_size, 'to_alipay_dict'):
                params['byte_size'] = self.byte_size.to_alipay_dict()
            else:
                params['byte_size'] = self.byte_size
        if self.file_name:
            if hasattr(self.file_name, 'to_alipay_dict'):
                params['file_name'] = self.file_name.to_alipay_dict()
            else:
                params['file_name'] = self.file_name
        if self.source_attachment_id:
            if hasattr(self.source_attachment_id, 'to_alipay_dict'):
                params['source_attachment_id'] = self.source_attachment_id.to_alipay_dict()
            else:
                params['source_attachment_id'] = self.source_attachment_id
        if self.source_download_url:
            if hasattr(self.source_download_url, 'to_alipay_dict'):
                params['source_download_url'] = self.source_download_url.to_alipay_dict()
            else:
                params['source_download_url'] = self.source_download_url
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = FxiaokeTenderAttachment()
        if 'byte_size' in d:
            o.byte_size = d['byte_size']
        if 'file_name' in d:
            o.file_name = d['file_name']
        if 'source_attachment_id' in d:
            o.source_attachment_id = d['source_attachment_id']
        if 'source_download_url' in d:
            o.source_download_url = d['source_download_url']
        return o


