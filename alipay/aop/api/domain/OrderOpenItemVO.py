#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *
from alipay.aop.api.domain.OrderOpenRefundVO import OrderOpenRefundVO


class OrderOpenItemVO(object):

    def __init__(self):
        self._applicable_shop_name = None
        self._course_info = None
        self._course_type = None
        self._gmt_cancel = None
        self._gmt_expire = None
        self._gmt_order_create = None
        self._gmt_pay = None
        self._gmt_refund = None
        self._gmt_verify = None
        self._merchant_contact = None
        self._merchant_order_no = None
        self._order_no = None
        self._order_status = None
        self._pay_amount_yuan = None
        self._pay_way = None
        self._refund_info = None
        self._refund_status = None
        self._trade_no = None
        self._verify_op_name = None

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
    def merchant_contact(self):
        return self._merchant_contact

    @merchant_contact.setter
    def merchant_contact(self, value):
        self._merchant_contact = value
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
    def pay_way(self):
        return self._pay_way

    @pay_way.setter
    def pay_way(self, value):
        self._pay_way = value
    @property
    def refund_info(self):
        return self._refund_info

    @refund_info.setter
    def refund_info(self, value):
        if isinstance(value, OrderOpenRefundVO):
            self._refund_info = value
        else:
            self._refund_info = OrderOpenRefundVO.from_alipay_dict(value)
    @property
    def refund_status(self):
        return self._refund_status

    @refund_status.setter
    def refund_status(self, value):
        self._refund_status = value
    @property
    def trade_no(self):
        return self._trade_no

    @trade_no.setter
    def trade_no(self, value):
        self._trade_no = value
    @property
    def verify_op_name(self):
        return self._verify_op_name

    @verify_op_name.setter
    def verify_op_name(self, value):
        self._verify_op_name = value


    def to_alipay_dict(self):
        params = dict()
        if self.applicable_shop_name:
            if hasattr(self.applicable_shop_name, 'to_alipay_dict'):
                params['applicable_shop_name'] = self.applicable_shop_name.to_alipay_dict()
            else:
                params['applicable_shop_name'] = self.applicable_shop_name
        if self.course_info:
            if hasattr(self.course_info, 'to_alipay_dict'):
                params['course_info'] = self.course_info.to_alipay_dict()
            else:
                params['course_info'] = self.course_info
        if self.course_type:
            if hasattr(self.course_type, 'to_alipay_dict'):
                params['course_type'] = self.course_type.to_alipay_dict()
            else:
                params['course_type'] = self.course_type
        if self.gmt_cancel:
            if hasattr(self.gmt_cancel, 'to_alipay_dict'):
                params['gmt_cancel'] = self.gmt_cancel.to_alipay_dict()
            else:
                params['gmt_cancel'] = self.gmt_cancel
        if self.gmt_expire:
            if hasattr(self.gmt_expire, 'to_alipay_dict'):
                params['gmt_expire'] = self.gmt_expire.to_alipay_dict()
            else:
                params['gmt_expire'] = self.gmt_expire
        if self.gmt_order_create:
            if hasattr(self.gmt_order_create, 'to_alipay_dict'):
                params['gmt_order_create'] = self.gmt_order_create.to_alipay_dict()
            else:
                params['gmt_order_create'] = self.gmt_order_create
        if self.gmt_pay:
            if hasattr(self.gmt_pay, 'to_alipay_dict'):
                params['gmt_pay'] = self.gmt_pay.to_alipay_dict()
            else:
                params['gmt_pay'] = self.gmt_pay
        if self.gmt_refund:
            if hasattr(self.gmt_refund, 'to_alipay_dict'):
                params['gmt_refund'] = self.gmt_refund.to_alipay_dict()
            else:
                params['gmt_refund'] = self.gmt_refund
        if self.gmt_verify:
            if hasattr(self.gmt_verify, 'to_alipay_dict'):
                params['gmt_verify'] = self.gmt_verify.to_alipay_dict()
            else:
                params['gmt_verify'] = self.gmt_verify
        if self.merchant_contact:
            if hasattr(self.merchant_contact, 'to_alipay_dict'):
                params['merchant_contact'] = self.merchant_contact.to_alipay_dict()
            else:
                params['merchant_contact'] = self.merchant_contact
        if self.merchant_order_no:
            if hasattr(self.merchant_order_no, 'to_alipay_dict'):
                params['merchant_order_no'] = self.merchant_order_no.to_alipay_dict()
            else:
                params['merchant_order_no'] = self.merchant_order_no
        if self.order_no:
            if hasattr(self.order_no, 'to_alipay_dict'):
                params['order_no'] = self.order_no.to_alipay_dict()
            else:
                params['order_no'] = self.order_no
        if self.order_status:
            if hasattr(self.order_status, 'to_alipay_dict'):
                params['order_status'] = self.order_status.to_alipay_dict()
            else:
                params['order_status'] = self.order_status
        if self.pay_amount_yuan:
            if hasattr(self.pay_amount_yuan, 'to_alipay_dict'):
                params['pay_amount_yuan'] = self.pay_amount_yuan.to_alipay_dict()
            else:
                params['pay_amount_yuan'] = self.pay_amount_yuan
        if self.pay_way:
            if hasattr(self.pay_way, 'to_alipay_dict'):
                params['pay_way'] = self.pay_way.to_alipay_dict()
            else:
                params['pay_way'] = self.pay_way
        if self.refund_info:
            if hasattr(self.refund_info, 'to_alipay_dict'):
                params['refund_info'] = self.refund_info.to_alipay_dict()
            else:
                params['refund_info'] = self.refund_info
        if self.refund_status:
            if hasattr(self.refund_status, 'to_alipay_dict'):
                params['refund_status'] = self.refund_status.to_alipay_dict()
            else:
                params['refund_status'] = self.refund_status
        if self.trade_no:
            if hasattr(self.trade_no, 'to_alipay_dict'):
                params['trade_no'] = self.trade_no.to_alipay_dict()
            else:
                params['trade_no'] = self.trade_no
        if self.verify_op_name:
            if hasattr(self.verify_op_name, 'to_alipay_dict'):
                params['verify_op_name'] = self.verify_op_name.to_alipay_dict()
            else:
                params['verify_op_name'] = self.verify_op_name
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = OrderOpenItemVO()
        if 'applicable_shop_name' in d:
            o.applicable_shop_name = d['applicable_shop_name']
        if 'course_info' in d:
            o.course_info = d['course_info']
        if 'course_type' in d:
            o.course_type = d['course_type']
        if 'gmt_cancel' in d:
            o.gmt_cancel = d['gmt_cancel']
        if 'gmt_expire' in d:
            o.gmt_expire = d['gmt_expire']
        if 'gmt_order_create' in d:
            o.gmt_order_create = d['gmt_order_create']
        if 'gmt_pay' in d:
            o.gmt_pay = d['gmt_pay']
        if 'gmt_refund' in d:
            o.gmt_refund = d['gmt_refund']
        if 'gmt_verify' in d:
            o.gmt_verify = d['gmt_verify']
        if 'merchant_contact' in d:
            o.merchant_contact = d['merchant_contact']
        if 'merchant_order_no' in d:
            o.merchant_order_no = d['merchant_order_no']
        if 'order_no' in d:
            o.order_no = d['order_no']
        if 'order_status' in d:
            o.order_status = d['order_status']
        if 'pay_amount_yuan' in d:
            o.pay_amount_yuan = d['pay_amount_yuan']
        if 'pay_way' in d:
            o.pay_way = d['pay_way']
        if 'refund_info' in d:
            o.refund_info = d['refund_info']
        if 'refund_status' in d:
            o.refund_status = d['refund_status']
        if 'trade_no' in d:
            o.trade_no = d['trade_no']
        if 'verify_op_name' in d:
            o.verify_op_name = d['verify_op_name']
        return o


