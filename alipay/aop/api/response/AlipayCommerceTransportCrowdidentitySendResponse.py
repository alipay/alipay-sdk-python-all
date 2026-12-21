#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse
from alipay.aop.api.domain.CrowdIdentityAuthModel import CrowdIdentityAuthModel


class AlipayCommerceTransportCrowdidentitySendResponse(AlipayResponse):

    def __init__(self):
        super(AlipayCommerceTransportCrowdidentitySendResponse, self).__init__()
        self._crowd_identity_auth_data = None

    @property
    def crowd_identity_auth_data(self):
        return self._crowd_identity_auth_data

    @crowd_identity_auth_data.setter
    def crowd_identity_auth_data(self, value):
        if isinstance(value, CrowdIdentityAuthModel):
            self._crowd_identity_auth_data = value
        else:
            self._crowd_identity_auth_data = CrowdIdentityAuthModel.from_alipay_dict(value)

    def parse_response_content(self, response_content):
        response = super(AlipayCommerceTransportCrowdidentitySendResponse, self).parse_response_content(response_content)
        if 'crowd_identity_auth_data' in response:
            self.crowd_identity_auth_data = response['crowd_identity_auth_data']
