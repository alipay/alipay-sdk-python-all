#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse
from alipay.aop.api.domain.EntrustAgreement import EntrustAgreement


class ZhimaCreditPeEntrustAgreementQueryResponse(AlipayResponse):

    def __init__(self):
        super(ZhimaCreditPeEntrustAgreementQueryResponse, self).__init__()
        self._agreement_list = None

    @property
    def agreement_list(self):
        return self._agreement_list

    @agreement_list.setter
    def agreement_list(self, value):
        if isinstance(value, list):
            self._agreement_list = list()
            for i in value:
                if isinstance(i, EntrustAgreement):
                    self._agreement_list.append(i)
                else:
                    self._agreement_list.append(EntrustAgreement.from_alipay_dict(i))

    def parse_response_content(self, response_content):
        response = super(ZhimaCreditPeEntrustAgreementQueryResponse, self).parse_response_content(response_content)
        if 'agreement_list' in response:
            self.agreement_list = response['agreement_list']
