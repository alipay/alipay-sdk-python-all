#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse
from alipay.aop.api.domain.CashbackCategoryDTO import CashbackCategoryDTO


class AlipayCommerceRetailCashbackcategoryBatchqueryResponse(AlipayResponse):

    def __init__(self):
        super(AlipayCommerceRetailCashbackcategoryBatchqueryResponse, self).__init__()
        self._category_list = None
        self._total_num = None

    @property
    def category_list(self):
        return self._category_list

    @category_list.setter
    def category_list(self, value):
        if isinstance(value, list):
            self._category_list = list()
            for i in value:
                if isinstance(i, CashbackCategoryDTO):
                    self._category_list.append(i)
                else:
                    self._category_list.append(CashbackCategoryDTO.from_alipay_dict(i))
    @property
    def total_num(self):
        return self._total_num

    @total_num.setter
    def total_num(self, value):
        self._total_num = value

    def parse_response_content(self, response_content):
        response = super(AlipayCommerceRetailCashbackcategoryBatchqueryResponse, self).parse_response_content(response_content)
        if 'category_list' in response:
            self.category_list = response['category_list']
        if 'total_num' in response:
            self.total_num = response['total_num']
