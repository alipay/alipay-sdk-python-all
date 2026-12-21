#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse


class ZhimaCreditPeEntrustEntrylinkCreateResponse(AlipayResponse):

    def __init__(self):
        super(ZhimaCreditPeEntrustEntrylinkCreateResponse, self).__init__()
        self._admitted = None
        self._expire_time = None
        self._wx_entry_url = None
        self._zfb_entry_url = None

    @property
    def admitted(self):
        return self._admitted

    @admitted.setter
    def admitted(self, value):
        self._admitted = value
    @property
    def expire_time(self):
        return self._expire_time

    @expire_time.setter
    def expire_time(self, value):
        self._expire_time = value
    @property
    def wx_entry_url(self):
        return self._wx_entry_url

    @wx_entry_url.setter
    def wx_entry_url(self, value):
        self._wx_entry_url = value
    @property
    def zfb_entry_url(self):
        return self._zfb_entry_url

    @zfb_entry_url.setter
    def zfb_entry_url(self, value):
        self._zfb_entry_url = value

    def parse_response_content(self, response_content):
        response = super(ZhimaCreditPeEntrustEntrylinkCreateResponse, self).parse_response_content(response_content)
        if 'admitted' in response:
            self.admitted = response['admitted']
        if 'expire_time' in response:
            self.expire_time = response['expire_time']
        if 'wx_entry_url' in response:
            self.wx_entry_url = response['wx_entry_url']
        if 'zfb_entry_url' in response:
            self.zfb_entry_url = response['zfb_entry_url']
