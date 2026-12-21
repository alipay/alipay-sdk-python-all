#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse


class DatadigitalAicsDevinVoiceTokenQueryResponse(AlipayResponse):

    def __init__(self):
        super(DatadigitalAicsDevinVoiceTokenQueryResponse, self).__init__()
        self._expires_at = None
        self._webrtc_token = None

    @property
    def expires_at(self):
        return self._expires_at

    @expires_at.setter
    def expires_at(self, value):
        self._expires_at = value
    @property
    def webrtc_token(self):
        return self._webrtc_token

    @webrtc_token.setter
    def webrtc_token(self, value):
        self._webrtc_token = value

    def parse_response_content(self, response_content):
        response = super(DatadigitalAicsDevinVoiceTokenQueryResponse, self).parse_response_content(response_content)
        if 'expires_at' in response:
            self.expires_at = response['expires_at']
        if 'webrtc_token' in response:
            self.webrtc_token = response['webrtc_token']
