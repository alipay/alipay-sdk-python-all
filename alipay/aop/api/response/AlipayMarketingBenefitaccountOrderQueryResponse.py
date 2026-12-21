#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse
from alipay.aop.api.domain.BenefitAccountFsFundInfoDTO import BenefitAccountFsFundInfoDTO


class AlipayMarketingBenefitaccountOrderQueryResponse(AlipayResponse):

    def __init__(self):
        super(AlipayMarketingBenefitaccountOrderQueryResponse, self).__init__()
        self._amount = None
        self._biz_dt = None
        self._biz_no = None
        self._fund_infos = None
        self._order_no = None
        self._status = None

    @property
    def amount(self):
        return self._amount

    @amount.setter
    def amount(self, value):
        self._amount = value
    @property
    def biz_dt(self):
        return self._biz_dt

    @biz_dt.setter
    def biz_dt(self, value):
        self._biz_dt = value
    @property
    def biz_no(self):
        return self._biz_no

    @biz_no.setter
    def biz_no(self, value):
        self._biz_no = value
    @property
    def fund_infos(self):
        return self._fund_infos

    @fund_infos.setter
    def fund_infos(self, value):
        if isinstance(value, list):
            self._fund_infos = list()
            for i in value:
                if isinstance(i, BenefitAccountFsFundInfoDTO):
                    self._fund_infos.append(i)
                else:
                    self._fund_infos.append(BenefitAccountFsFundInfoDTO.from_alipay_dict(i))
    @property
    def order_no(self):
        return self._order_no

    @order_no.setter
    def order_no(self, value):
        self._order_no = value
    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        self._status = value

    def parse_response_content(self, response_content):
        response = super(AlipayMarketingBenefitaccountOrderQueryResponse, self).parse_response_content(response_content)
        if 'amount' in response:
            self.amount = response['amount']
        if 'biz_dt' in response:
            self.biz_dt = response['biz_dt']
        if 'biz_no' in response:
            self.biz_no = response['biz_no']
        if 'fund_infos' in response:
            self.fund_infos = response['fund_infos']
        if 'order_no' in response:
            self.order_no = response['order_no']
        if 'status' in response:
            self.status = response['status']
