#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse


class AlipayAipayAgentPaymentPrecreateResponse(AlipayResponse):

    def __init__(self):
        super(AlipayAipayAgentPaymentPrecreateResponse, self).__init__()
        self._access_status = None
        self._amount = None
        self._amt_pre_pay_id = None
        self._currency = None
        self._goods_name = None
        self._onboarding = None
        self._out_trade_no = None
        self._pay_before = None
        self._qr_code_url = None
        self._resource_url = None

    @property
    def access_status(self):
        return self._access_status

    @access_status.setter
    def access_status(self, value):
        self._access_status = value
    @property
    def amount(self):
        return self._amount

    @amount.setter
    def amount(self, value):
        self._amount = value
    @property
    def amt_pre_pay_id(self):
        return self._amt_pre_pay_id

    @amt_pre_pay_id.setter
    def amt_pre_pay_id(self, value):
        self._amt_pre_pay_id = value
    @property
    def currency(self):
        return self._currency

    @currency.setter
    def currency(self, value):
        self._currency = value
    @property
    def goods_name(self):
        return self._goods_name

    @goods_name.setter
    def goods_name(self, value):
        self._goods_name = value
    @property
    def onboarding(self):
        return self._onboarding

    @onboarding.setter
    def onboarding(self, value):
        self._onboarding = value
    @property
    def out_trade_no(self):
        return self._out_trade_no

    @out_trade_no.setter
    def out_trade_no(self, value):
        self._out_trade_no = value
    @property
    def pay_before(self):
        return self._pay_before

    @pay_before.setter
    def pay_before(self, value):
        self._pay_before = value
    @property
    def qr_code_url(self):
        return self._qr_code_url

    @qr_code_url.setter
    def qr_code_url(self, value):
        self._qr_code_url = value
    @property
    def resource_url(self):
        return self._resource_url

    @resource_url.setter
    def resource_url(self, value):
        self._resource_url = value

    def parse_response_content(self, response_content):
        response = super(AlipayAipayAgentPaymentPrecreateResponse, self).parse_response_content(response_content)
        if 'access_status' in response:
            self.access_status = response['access_status']
        if 'amount' in response:
            self.amount = response['amount']
        if 'amt_pre_pay_id' in response:
            self.amt_pre_pay_id = response['amt_pre_pay_id']
        if 'currency' in response:
            self.currency = response['currency']
        if 'goods_name' in response:
            self.goods_name = response['goods_name']
        if 'onboarding' in response:
            self.onboarding = response['onboarding']
        if 'out_trade_no' in response:
            self.out_trade_no = response['out_trade_no']
        if 'pay_before' in response:
            self.pay_before = response['pay_before']
        if 'qr_code_url' in response:
            self.qr_code_url = response['qr_code_url']
        if 'resource_url' in response:
            self.resource_url = response['resource_url']
