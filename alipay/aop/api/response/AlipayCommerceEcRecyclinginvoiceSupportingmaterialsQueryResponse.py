#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse
from alipay.aop.api.domain.SupportingMaterial import SupportingMaterial


class AlipayCommerceEcRecyclinginvoiceSupportingmaterialsQueryResponse(AlipayResponse):

    def __init__(self):
        super(AlipayCommerceEcRecyclinginvoiceSupportingmaterialsQueryResponse, self).__init__()
        self._supporting_material_list = None

    @property
    def supporting_material_list(self):
        return self._supporting_material_list

    @supporting_material_list.setter
    def supporting_material_list(self, value):
        if isinstance(value, list):
            self._supporting_material_list = list()
            for i in value:
                if isinstance(i, SupportingMaterial):
                    self._supporting_material_list.append(i)
                else:
                    self._supporting_material_list.append(SupportingMaterial.from_alipay_dict(i))

    def parse_response_content(self, response_content):
        response = super(AlipayCommerceEcRecyclinginvoiceSupportingmaterialsQueryResponse, self).parse_response_content(response_content)
        if 'supporting_material_list' in response:
            self.supporting_material_list = response['supporting_material_list']
