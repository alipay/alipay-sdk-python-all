#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse
from alipay.aop.api.domain.InsPetProfile import InsPetProfile


class AlipayInsPetUserprofileBatchqueryResponse(AlipayResponse):

    def __init__(self):
        super(AlipayInsPetUserprofileBatchqueryResponse, self).__init__()
        self._pet_list = None

    @property
    def pet_list(self):
        return self._pet_list

    @pet_list.setter
    def pet_list(self, value):
        if isinstance(value, list):
            self._pet_list = list()
            for i in value:
                if isinstance(i, InsPetProfile):
                    self._pet_list.append(i)
                else:
                    self._pet_list.append(InsPetProfile.from_alipay_dict(i))

    def parse_response_content(self, response_content):
        response = super(AlipayInsPetUserprofileBatchqueryResponse, self).parse_response_content(response_content)
        if 'pet_list' in response:
            self.pet_list = response['pet_list']
