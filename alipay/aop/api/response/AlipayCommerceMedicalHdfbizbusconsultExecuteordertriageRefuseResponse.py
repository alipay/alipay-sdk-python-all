#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse


class AlipayCommerceMedicalHdfbizbusconsultExecuteordertriageRefuseResponse(AlipayResponse):

    def __init__(self):
        super(AlipayCommerceMedicalHdfbizbusconsultExecuteordertriageRefuseResponse, self).__init__()
        self._triage_status = None

    @property
    def triage_status(self):
        return self._triage_status

    @triage_status.setter
    def triage_status(self, value):
        self._triage_status = value

    def parse_response_content(self, response_content):
        response = super(AlipayCommerceMedicalHdfbizbusconsultExecuteordertriageRefuseResponse, self).parse_response_content(response_content)
        if 'triage_status' in response:
            self.triage_status = response['triage_status']
