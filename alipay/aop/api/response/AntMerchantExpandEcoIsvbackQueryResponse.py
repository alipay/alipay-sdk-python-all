#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse
from alipay.aop.api.domain.AssetEcoOrderIsvBackDetail import AssetEcoOrderIsvBackDetail


class AntMerchantExpandEcoIsvbackQueryResponse(AlipayResponse):

    def __init__(self):
        super(AntMerchantExpandEcoIsvbackQueryResponse, self).__init__()
        self._eco_order_isv_back_details = None
        self._has_next_page = None

    @property
    def eco_order_isv_back_details(self):
        return self._eco_order_isv_back_details

    @eco_order_isv_back_details.setter
    def eco_order_isv_back_details(self, value):
        if isinstance(value, AssetEcoOrderIsvBackDetail):
            self._eco_order_isv_back_details = value
        else:
            self._eco_order_isv_back_details = AssetEcoOrderIsvBackDetail.from_alipay_dict(value)
    @property
    def has_next_page(self):
        return self._has_next_page

    @has_next_page.setter
    def has_next_page(self, value):
        self._has_next_page = value

    def parse_response_content(self, response_content):
        response = super(AntMerchantExpandEcoIsvbackQueryResponse, self).parse_response_content(response_content)
        if 'eco_order_isv_back_details' in response:
            self.eco_order_isv_back_details = response['eco_order_isv_back_details']
        if 'has_next_page' in response:
            self.has_next_page = response['has_next_page']
