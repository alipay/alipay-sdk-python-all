#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse


class AlipayPcreditLoanPcloandataprodRpadatacollectSendResponse(AlipayResponse):

    def __init__(self):
        super(AlipayPcreditLoanPcloandataprodRpadatacollectSendResponse, self).__init__()


    def parse_response_content(self, response_content):
        response = super(AlipayPcreditLoanPcloandataprodRpadatacollectSendResponse, self).parse_response_content(response_content)
