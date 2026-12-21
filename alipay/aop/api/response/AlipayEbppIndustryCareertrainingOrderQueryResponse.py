#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse


class AlipayEbppIndustryCareertrainingOrderQueryResponse(AlipayResponse):

    def __init__(self):
        super(AlipayEbppIndustryCareertrainingOrderQueryResponse, self).__init__()
        self._amount_yuan = None
        self._applicable_shop_name = None
        self._course_info = None
        self._course_type = None
        self._gmt_cancel = None
        self._gmt_expire = None
        self._gmt_order_create = None
        self._gmt_pay = None
        self._gmt_refund = None
        self._gmt_verify = None
        self._merchant_order_no = None
        self._order_no = None
        self._order_status = None
        self._pay_amount_yuan = None
        self._trade_no = None
        self._user_phone_no = None
        self._verify_op_name = None
        self._verify_shop_name = None

    @property
    def amount_yuan(self):
        return self._amount_yuan

    @amount_yuan.setter
    def amount_yuan(self, value):
        self._amount_yuan = value
    @property
    def applicable_shop_name(self):
        return self._applicable_shop_name

    @applicable_shop_name.setter
    def applicable_shop_name(self, value):
        self._applicable_shop_name = value
    @property
    def course_info(self):
        return self._course_info

    @course_info.setter
    def course_info(self, value):
        self._course_info = value
    @property
    def course_type(self):
        return self._course_type

    @course_type.setter
    def course_type(self, value):
        self._course_type = value
    @property
    def gmt_cancel(self):
        return self._gmt_cancel

    @gmt_cancel.setter
    def gmt_cancel(self, value):
        self._gmt_cancel = value
    @property
    def gmt_expire(self):
        return self._gmt_expire

    @gmt_expire.setter
    def gmt_expire(self, value):
        self._gmt_expire = value
    @property
    def gmt_order_create(self):
        return self._gmt_order_create

    @gmt_order_create.setter
    def gmt_order_create(self, value):
        self._gmt_order_create = value
    @property
    def gmt_pay(self):
        return self._gmt_pay

    @gmt_pay.setter
    def gmt_pay(self, value):
        self._gmt_pay = value
    @property
    def gmt_refund(self):
        return self._gmt_refund

    @gmt_refund.setter
    def gmt_refund(self, value):
        self._gmt_refund = value
    @property
    def gmt_verify(self):
        return self._gmt_verify

    @gmt_verify.setter
    def gmt_verify(self, value):
        self._gmt_verify = value
    @property
    def merchant_order_no(self):
        return self._merchant_order_no

    @merchant_order_no.setter
    def merchant_order_no(self, value):
        self._merchant_order_no = value
    @property
    def order_no(self):
        return self._order_no

    @order_no.setter
    def order_no(self, value):
        self._order_no = value
    @property
    def order_status(self):
        return self._order_status

    @order_status.setter
    def order_status(self, value):
        self._order_status = value
    @property
    def pay_amount_yuan(self):
        return self._pay_amount_yuan

    @pay_amount_yuan.setter
    def pay_amount_yuan(self, value):
        self._pay_amount_yuan = value
    @property
    def trade_no(self):
        return self._trade_no

    @trade_no.setter
    def trade_no(self, value):
        self._trade_no = value
    @property
    def user_phone_no(self):
        return self._user_phone_no

    @user_phone_no.setter
    def user_phone_no(self, value):
        self._user_phone_no = value
    @property
    def verify_op_name(self):
        return self._verify_op_name

    @verify_op_name.setter
    def verify_op_name(self, value):
        self._verify_op_name = value
    @property
    def verify_shop_name(self):
        return self._verify_shop_name

    @verify_shop_name.setter
    def verify_shop_name(self, value):
        self._verify_shop_name = value

    def parse_response_content(self, response_content):
        response = super(AlipayEbppIndustryCareertrainingOrderQueryResponse, self).parse_response_content(response_content)
        if 'amount_yuan' in response:
            self.amount_yuan = response['amount_yuan']
        if 'applicable_shop_name' in response:
            self.applicable_shop_name = response['applicable_shop_name']
        if 'course_info' in response:
            self.course_info = response['course_info']
        if 'course_type' in response:
            self.course_type = response['course_type']
        if 'gmt_cancel' in response:
            self.gmt_cancel = response['gmt_cancel']
        if 'gmt_expire' in response:
            self.gmt_expire = response['gmt_expire']
        if 'gmt_order_create' in response:
            self.gmt_order_create = response['gmt_order_create']
        if 'gmt_pay' in response:
            self.gmt_pay = response['gmt_pay']
        if 'gmt_refund' in response:
            self.gmt_refund = response['gmt_refund']
        if 'gmt_verify' in response:
            self.gmt_verify = response['gmt_verify']
        if 'merchant_order_no' in response:
            self.merchant_order_no = response['merchant_order_no']
        if 'order_no' in response:
            self.order_no = response['order_no']
        if 'order_status' in response:
            self.order_status = response['order_status']
        if 'pay_amount_yuan' in response:
            self.pay_amount_yuan = response['pay_amount_yuan']
        if 'trade_no' in response:
            self.trade_no = response['trade_no']
        if 'user_phone_no' in response:
            self.user_phone_no = response['user_phone_no']
        if 'verify_op_name' in response:
            self.verify_op_name = response['verify_op_name']
        if 'verify_shop_name' in response:
            self.verify_shop_name = response['verify_shop_name']
