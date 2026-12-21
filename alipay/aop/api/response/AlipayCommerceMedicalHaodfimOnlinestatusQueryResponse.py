#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse


class AlipayCommerceMedicalHaodfimOnlinestatusQueryResponse(AlipayResponse):

    def __init__(self):
        super(AlipayCommerceMedicalHaodfimOnlinestatusQueryResponse, self).__init__()
        self._online = None

    @property
    def online(self):
        return self._online

    @online.setter
    def online(self, value):
        self._online = value

    def parse_response_content(self, response_content):
        response = super(AlipayCommerceMedicalHaodfimOnlinestatusQueryResponse, self).parse_response_content(response_content)
        if 'online' in response:
            self.online = response['online']
