#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse


class AlipayCommerceMedicalHdfbizbusconsultExecuteordertriageConfirmResponse(AlipayResponse):

    def __init__(self):
        super(AlipayCommerceMedicalHdfbizbusconsultExecuteordertriageConfirmResponse, self).__init__()
        self._pass_status = None

    @property
    def pass_status(self):
        return self._pass_status

    @pass_status.setter
    def pass_status(self, value):
        self._pass_status = value

    def parse_response_content(self, response_content):
        response = super(AlipayCommerceMedicalHdfbizbusconsultExecuteordertriageConfirmResponse, self).parse_response_content(response_content)
        if 'pass_status' in response:
            self.pass_status = response['pass_status']
