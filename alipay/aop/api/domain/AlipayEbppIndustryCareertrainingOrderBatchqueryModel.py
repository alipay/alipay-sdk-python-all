#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class AlipayEbppIndustryCareertrainingOrderBatchqueryModel(object):

    def __init__(self):
        self._course_name = None
        self._gmt_cancel_end = None
        self._gmt_cancel_start = None
        self._gmt_expire_end = None
        self._gmt_expire_start = None
        self._gmt_order_create_end = None
        self._gmt_order_create_start = None
        self._gmt_pay_end = None
        self._gmt_pay_start = None
        self._gmt_refund_end = None
        self._gmt_refund_start = None
        self._order_no = None
        self._order_status_list = None
        self._page_num = None
        self._page_size = None
        self._trade_no = None
        self._user_phone = None

    @property
    def course_name(self):
        return self._course_name

    @course_name.setter
    def course_name(self, value):
        self._course_name = value
    @property
    def gmt_cancel_end(self):
        return self._gmt_cancel_end

    @gmt_cancel_end.setter
    def gmt_cancel_end(self, value):
        self._gmt_cancel_end = value
    @property
    def gmt_cancel_start(self):
        return self._gmt_cancel_start

    @gmt_cancel_start.setter
    def gmt_cancel_start(self, value):
        self._gmt_cancel_start = value
    @property
    def gmt_expire_end(self):
        return self._gmt_expire_end

    @gmt_expire_end.setter
    def gmt_expire_end(self, value):
        self._gmt_expire_end = value
    @property
    def gmt_expire_start(self):
        return self._gmt_expire_start

    @gmt_expire_start.setter
    def gmt_expire_start(self, value):
        self._gmt_expire_start = value
    @property
    def gmt_order_create_end(self):
        return self._gmt_order_create_end

    @gmt_order_create_end.setter
    def gmt_order_create_end(self, value):
        self._gmt_order_create_end = value
    @property
    def gmt_order_create_start(self):
        return self._gmt_order_create_start

    @gmt_order_create_start.setter
    def gmt_order_create_start(self, value):
        self._gmt_order_create_start = value
    @property
    def gmt_pay_end(self):
        return self._gmt_pay_end

    @gmt_pay_end.setter
    def gmt_pay_end(self, value):
        self._gmt_pay_end = value
    @property
    def gmt_pay_start(self):
        return self._gmt_pay_start

    @gmt_pay_start.setter
    def gmt_pay_start(self, value):
        self._gmt_pay_start = value
    @property
    def gmt_refund_end(self):
        return self._gmt_refund_end

    @gmt_refund_end.setter
    def gmt_refund_end(self, value):
        self._gmt_refund_end = value
    @property
    def gmt_refund_start(self):
        return self._gmt_refund_start

    @gmt_refund_start.setter
    def gmt_refund_start(self, value):
        self._gmt_refund_start = value
    @property
    def order_no(self):
        return self._order_no

    @order_no.setter
    def order_no(self, value):
        self._order_no = value
    @property
    def order_status_list(self):
        return self._order_status_list

    @order_status_list.setter
    def order_status_list(self, value):
        if isinstance(value, list):
            self._order_status_list = list()
            for i in value:
                self._order_status_list.append(i)
    @property
    def page_num(self):
        return self._page_num

    @page_num.setter
    def page_num(self, value):
        self._page_num = value
    @property
    def page_size(self):
        return self._page_size

    @page_size.setter
    def page_size(self, value):
        self._page_size = value
    @property
    def trade_no(self):
        return self._trade_no

    @trade_no.setter
    def trade_no(self, value):
        self._trade_no = value
    @property
    def user_phone(self):
        return self._user_phone

    @user_phone.setter
    def user_phone(self, value):
        self._user_phone = value


    def to_alipay_dict(self):
        params = dict()
        if self.course_name:
            if hasattr(self.course_name, 'to_alipay_dict'):
                params['course_name'] = self.course_name.to_alipay_dict()
            else:
                params['course_name'] = self.course_name
        if self.gmt_cancel_end:
            if hasattr(self.gmt_cancel_end, 'to_alipay_dict'):
                params['gmt_cancel_end'] = self.gmt_cancel_end.to_alipay_dict()
            else:
                params['gmt_cancel_end'] = self.gmt_cancel_end
        if self.gmt_cancel_start:
            if hasattr(self.gmt_cancel_start, 'to_alipay_dict'):
                params['gmt_cancel_start'] = self.gmt_cancel_start.to_alipay_dict()
            else:
                params['gmt_cancel_start'] = self.gmt_cancel_start
        if self.gmt_expire_end:
            if hasattr(self.gmt_expire_end, 'to_alipay_dict'):
                params['gmt_expire_end'] = self.gmt_expire_end.to_alipay_dict()
            else:
                params['gmt_expire_end'] = self.gmt_expire_end
        if self.gmt_expire_start:
            if hasattr(self.gmt_expire_start, 'to_alipay_dict'):
                params['gmt_expire_start'] = self.gmt_expire_start.to_alipay_dict()
            else:
                params['gmt_expire_start'] = self.gmt_expire_start
        if self.gmt_order_create_end:
            if hasattr(self.gmt_order_create_end, 'to_alipay_dict'):
                params['gmt_order_create_end'] = self.gmt_order_create_end.to_alipay_dict()
            else:
                params['gmt_order_create_end'] = self.gmt_order_create_end
        if self.gmt_order_create_start:
            if hasattr(self.gmt_order_create_start, 'to_alipay_dict'):
                params['gmt_order_create_start'] = self.gmt_order_create_start.to_alipay_dict()
            else:
                params['gmt_order_create_start'] = self.gmt_order_create_start
        if self.gmt_pay_end:
            if hasattr(self.gmt_pay_end, 'to_alipay_dict'):
                params['gmt_pay_end'] = self.gmt_pay_end.to_alipay_dict()
            else:
                params['gmt_pay_end'] = self.gmt_pay_end
        if self.gmt_pay_start:
            if hasattr(self.gmt_pay_start, 'to_alipay_dict'):
                params['gmt_pay_start'] = self.gmt_pay_start.to_alipay_dict()
            else:
                params['gmt_pay_start'] = self.gmt_pay_start
        if self.gmt_refund_end:
            if hasattr(self.gmt_refund_end, 'to_alipay_dict'):
                params['gmt_refund_end'] = self.gmt_refund_end.to_alipay_dict()
            else:
                params['gmt_refund_end'] = self.gmt_refund_end
        if self.gmt_refund_start:
            if hasattr(self.gmt_refund_start, 'to_alipay_dict'):
                params['gmt_refund_start'] = self.gmt_refund_start.to_alipay_dict()
            else:
                params['gmt_refund_start'] = self.gmt_refund_start
        if self.order_no:
            if hasattr(self.order_no, 'to_alipay_dict'):
                params['order_no'] = self.order_no.to_alipay_dict()
            else:
                params['order_no'] = self.order_no
        if self.order_status_list:
            if isinstance(self.order_status_list, list):
                for i in range(0, len(self.order_status_list)):
                    element = self.order_status_list[i]
                    if hasattr(element, 'to_alipay_dict'):
                        self.order_status_list[i] = element.to_alipay_dict()
            if hasattr(self.order_status_list, 'to_alipay_dict'):
                params['order_status_list'] = self.order_status_list.to_alipay_dict()
            else:
                params['order_status_list'] = self.order_status_list
        if self.page_num:
            if hasattr(self.page_num, 'to_alipay_dict'):
                params['page_num'] = self.page_num.to_alipay_dict()
            else:
                params['page_num'] = self.page_num
        if self.page_size:
            if hasattr(self.page_size, 'to_alipay_dict'):
                params['page_size'] = self.page_size.to_alipay_dict()
            else:
                params['page_size'] = self.page_size
        if self.trade_no:
            if hasattr(self.trade_no, 'to_alipay_dict'):
                params['trade_no'] = self.trade_no.to_alipay_dict()
            else:
                params['trade_no'] = self.trade_no
        if self.user_phone:
            if hasattr(self.user_phone, 'to_alipay_dict'):
                params['user_phone'] = self.user_phone.to_alipay_dict()
            else:
                params['user_phone'] = self.user_phone
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AlipayEbppIndustryCareertrainingOrderBatchqueryModel()
        if 'course_name' in d:
            o.course_name = d['course_name']
        if 'gmt_cancel_end' in d:
            o.gmt_cancel_end = d['gmt_cancel_end']
        if 'gmt_cancel_start' in d:
            o.gmt_cancel_start = d['gmt_cancel_start']
        if 'gmt_expire_end' in d:
            o.gmt_expire_end = d['gmt_expire_end']
        if 'gmt_expire_start' in d:
            o.gmt_expire_start = d['gmt_expire_start']
        if 'gmt_order_create_end' in d:
            o.gmt_order_create_end = d['gmt_order_create_end']
        if 'gmt_order_create_start' in d:
            o.gmt_order_create_start = d['gmt_order_create_start']
        if 'gmt_pay_end' in d:
            o.gmt_pay_end = d['gmt_pay_end']
        if 'gmt_pay_start' in d:
            o.gmt_pay_start = d['gmt_pay_start']
        if 'gmt_refund_end' in d:
            o.gmt_refund_end = d['gmt_refund_end']
        if 'gmt_refund_start' in d:
            o.gmt_refund_start = d['gmt_refund_start']
        if 'order_no' in d:
            o.order_no = d['order_no']
        if 'order_status_list' in d:
            o.order_status_list = d['order_status_list']
        if 'page_num' in d:
            o.page_num = d['page_num']
        if 'page_size' in d:
            o.page_size = d['page_size']
        if 'trade_no' in d:
            o.trade_no = d['trade_no']
        if 'user_phone' in d:
            o.user_phone = d['user_phone']
        return o


