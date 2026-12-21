#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse
from alipay.aop.api.domain.MatchData import MatchData


class AlipayCommerceMedicalInquiryMatchdataQueryResponse(AlipayResponse):

    def __init__(self):
        super(AlipayCommerceMedicalInquiryMatchdataQueryResponse, self).__init__()
        self._data_type = None
        self._match_data_list = None

    @property
    def data_type(self):
        return self._data_type

    @data_type.setter
    def data_type(self, value):
        self._data_type = value
    @property
    def match_data_list(self):
        return self._match_data_list

    @match_data_list.setter
    def match_data_list(self, value):
        if isinstance(value, list):
            self._match_data_list = list()
            for i in value:
                if isinstance(i, MatchData):
                    self._match_data_list.append(i)
                else:
                    self._match_data_list.append(MatchData.from_alipay_dict(i))

    def parse_response_content(self, response_content):
        response = super(AlipayCommerceMedicalInquiryMatchdataQueryResponse, self).parse_response_content(response_content)
        if 'data_type' in response:
            self.data_type = response['data_type']
        if 'match_data_list' in response:
            self.match_data_list = response['match_data_list']
