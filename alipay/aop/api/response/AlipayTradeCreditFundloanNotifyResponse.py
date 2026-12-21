#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse


class AlipayTradeCreditFundloanNotifyResponse(AlipayResponse):

    def __init__(self):
        super(AlipayTradeCreditFundloanNotifyResponse, self).__init__()


    def parse_response_content(self, response_content):
        response = super(AlipayTradeCreditFundloanNotifyResponse, self).parse_response_content(response_content)
