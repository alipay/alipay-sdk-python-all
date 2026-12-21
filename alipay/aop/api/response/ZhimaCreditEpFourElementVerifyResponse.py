#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse
from alipay.aop.api.domain.EpFourElementBasicInfo import EpFourElementBasicInfo


class ZhimaCreditEpFourElementVerifyResponse(AlipayResponse):

    def __init__(self):
        super(ZhimaCreditEpFourElementVerifyResponse, self).__init__()
        self._basic_info = None
        self._cert_no_result = None
        self._credit_code = None
        self._credit_code_result = None
        self._data_found = None
        self._ent_name = None
        self._ent_name_result = None
        self._fr_cert_no = None
        self._fr_name = None
        self._fr_name_result = None
        self._reg_no = None
        self._result_code = None

    @property
    def basic_info(self):
        return self._basic_info

    @basic_info.setter
    def basic_info(self, value):
        if isinstance(value, EpFourElementBasicInfo):
            self._basic_info = value
        else:
            self._basic_info = EpFourElementBasicInfo.from_alipay_dict(value)
    @property
    def cert_no_result(self):
        return self._cert_no_result

    @cert_no_result.setter
    def cert_no_result(self, value):
        self._cert_no_result = value
    @property
    def credit_code(self):
        return self._credit_code

    @credit_code.setter
    def credit_code(self, value):
        self._credit_code = value
    @property
    def credit_code_result(self):
        return self._credit_code_result

    @credit_code_result.setter
    def credit_code_result(self, value):
        self._credit_code_result = value
    @property
    def data_found(self):
        return self._data_found

    @data_found.setter
    def data_found(self, value):
        self._data_found = value
    @property
    def ent_name(self):
        return self._ent_name

    @ent_name.setter
    def ent_name(self, value):
        self._ent_name = value
    @property
    def ent_name_result(self):
        return self._ent_name_result

    @ent_name_result.setter
    def ent_name_result(self, value):
        self._ent_name_result = value
    @property
    def fr_cert_no(self):
        return self._fr_cert_no

    @fr_cert_no.setter
    def fr_cert_no(self, value):
        self._fr_cert_no = value
    @property
    def fr_name(self):
        return self._fr_name

    @fr_name.setter
    def fr_name(self, value):
        self._fr_name = value
    @property
    def fr_name_result(self):
        return self._fr_name_result

    @fr_name_result.setter
    def fr_name_result(self, value):
        self._fr_name_result = value
    @property
    def reg_no(self):
        return self._reg_no

    @reg_no.setter
    def reg_no(self, value):
        self._reg_no = value
    @property
    def result_code(self):
        return self._result_code

    @result_code.setter
    def result_code(self, value):
        self._result_code = value

    def parse_response_content(self, response_content):
        response = super(ZhimaCreditEpFourElementVerifyResponse, self).parse_response_content(response_content)
        if 'basic_info' in response:
            self.basic_info = response['basic_info']
        if 'cert_no_result' in response:
            self.cert_no_result = response['cert_no_result']
        if 'credit_code' in response:
            self.credit_code = response['credit_code']
        if 'credit_code_result' in response:
            self.credit_code_result = response['credit_code_result']
        if 'data_found' in response:
            self.data_found = response['data_found']
        if 'ent_name' in response:
            self.ent_name = response['ent_name']
        if 'ent_name_result' in response:
            self.ent_name_result = response['ent_name_result']
        if 'fr_cert_no' in response:
            self.fr_cert_no = response['fr_cert_no']
        if 'fr_name' in response:
            self.fr_name = response['fr_name']
        if 'fr_name_result' in response:
            self.fr_name_result = response['fr_name_result']
        if 'reg_no' in response:
            self.reg_no = response['reg_no']
        if 'result_code' in response:
            self.result_code = response['result_code']
