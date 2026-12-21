#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse
from alipay.aop.api.domain.AcademicScheduleInfo import AcademicScheduleInfo


class AlipayCommerceEducateAcademicScheduleQueryResponse(AlipayResponse):

    def __init__(self):
        super(AlipayCommerceEducateAcademicScheduleQueryResponse, self).__init__()
        self._schedule_list = None
        self._total = None

    @property
    def schedule_list(self):
        return self._schedule_list

    @schedule_list.setter
    def schedule_list(self, value):
        if isinstance(value, list):
            self._schedule_list = list()
            for i in value:
                if isinstance(i, AcademicScheduleInfo):
                    self._schedule_list.append(i)
                else:
                    self._schedule_list.append(AcademicScheduleInfo.from_alipay_dict(i))
    @property
    def total(self):
        return self._total

    @total.setter
    def total(self, value):
        self._total = value

    def parse_response_content(self, response_content):
        response = super(AlipayCommerceEducateAcademicScheduleQueryResponse, self).parse_response_content(response_content)
        if 'schedule_list' in response:
            self.schedule_list = response['schedule_list']
        if 'total' in response:
            self.total = response['total']
