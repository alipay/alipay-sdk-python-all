#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class TmallConvTransDetail(object):

    def __init__(self):
        self._clk_date = None
        self._conv_ad_id = None
        self._conv_ad_name = None
        self._conv_group_id = None
        self._conv_group_name = None
        self._conv_plan_id = None
        self._conv_plan_name = None
        self._entity_name = None
        self._entity_no = None
        self._entity_out_item_id = None
        self._primary_conv_type = None
        self._primary_conv_type_code = None
        self._sub_order_no = None
        self._trade_amount = None
        self._trade_date = None
        self._trade_no = None
        self._trade_pay_time = None
        self._trade_pid = None

    @property
    def clk_date(self):
        return self._clk_date

    @clk_date.setter
    def clk_date(self, value):
        self._clk_date = value
    @property
    def conv_ad_id(self):
        return self._conv_ad_id

    @conv_ad_id.setter
    def conv_ad_id(self, value):
        self._conv_ad_id = value
    @property
    def conv_ad_name(self):
        return self._conv_ad_name

    @conv_ad_name.setter
    def conv_ad_name(self, value):
        self._conv_ad_name = value
    @property
    def conv_group_id(self):
        return self._conv_group_id

    @conv_group_id.setter
    def conv_group_id(self, value):
        self._conv_group_id = value
    @property
    def conv_group_name(self):
        return self._conv_group_name

    @conv_group_name.setter
    def conv_group_name(self, value):
        self._conv_group_name = value
    @property
    def conv_plan_id(self):
        return self._conv_plan_id

    @conv_plan_id.setter
    def conv_plan_id(self, value):
        self._conv_plan_id = value
    @property
    def conv_plan_name(self):
        return self._conv_plan_name

    @conv_plan_name.setter
    def conv_plan_name(self, value):
        self._conv_plan_name = value
    @property
    def entity_name(self):
        return self._entity_name

    @entity_name.setter
    def entity_name(self, value):
        self._entity_name = value
    @property
    def entity_no(self):
        return self._entity_no

    @entity_no.setter
    def entity_no(self, value):
        self._entity_no = value
    @property
    def entity_out_item_id(self):
        return self._entity_out_item_id

    @entity_out_item_id.setter
    def entity_out_item_id(self, value):
        self._entity_out_item_id = value
    @property
    def primary_conv_type(self):
        return self._primary_conv_type

    @primary_conv_type.setter
    def primary_conv_type(self, value):
        self._primary_conv_type = value
    @property
    def primary_conv_type_code(self):
        return self._primary_conv_type_code

    @primary_conv_type_code.setter
    def primary_conv_type_code(self, value):
        self._primary_conv_type_code = value
    @property
    def sub_order_no(self):
        return self._sub_order_no

    @sub_order_no.setter
    def sub_order_no(self, value):
        self._sub_order_no = value
    @property
    def trade_amount(self):
        return self._trade_amount

    @trade_amount.setter
    def trade_amount(self, value):
        self._trade_amount = value
    @property
    def trade_date(self):
        return self._trade_date

    @trade_date.setter
    def trade_date(self, value):
        self._trade_date = value
    @property
    def trade_no(self):
        return self._trade_no

    @trade_no.setter
    def trade_no(self, value):
        self._trade_no = value
    @property
    def trade_pay_time(self):
        return self._trade_pay_time

    @trade_pay_time.setter
    def trade_pay_time(self, value):
        self._trade_pay_time = value
    @property
    def trade_pid(self):
        return self._trade_pid

    @trade_pid.setter
    def trade_pid(self, value):
        self._trade_pid = value


    def to_alipay_dict(self):
        params = dict()
        if self.clk_date:
            if hasattr(self.clk_date, 'to_alipay_dict'):
                params['clk_date'] = self.clk_date.to_alipay_dict()
            else:
                params['clk_date'] = self.clk_date
        if self.conv_ad_id:
            if hasattr(self.conv_ad_id, 'to_alipay_dict'):
                params['conv_ad_id'] = self.conv_ad_id.to_alipay_dict()
            else:
                params['conv_ad_id'] = self.conv_ad_id
        if self.conv_ad_name:
            if hasattr(self.conv_ad_name, 'to_alipay_dict'):
                params['conv_ad_name'] = self.conv_ad_name.to_alipay_dict()
            else:
                params['conv_ad_name'] = self.conv_ad_name
        if self.conv_group_id:
            if hasattr(self.conv_group_id, 'to_alipay_dict'):
                params['conv_group_id'] = self.conv_group_id.to_alipay_dict()
            else:
                params['conv_group_id'] = self.conv_group_id
        if self.conv_group_name:
            if hasattr(self.conv_group_name, 'to_alipay_dict'):
                params['conv_group_name'] = self.conv_group_name.to_alipay_dict()
            else:
                params['conv_group_name'] = self.conv_group_name
        if self.conv_plan_id:
            if hasattr(self.conv_plan_id, 'to_alipay_dict'):
                params['conv_plan_id'] = self.conv_plan_id.to_alipay_dict()
            else:
                params['conv_plan_id'] = self.conv_plan_id
        if self.conv_plan_name:
            if hasattr(self.conv_plan_name, 'to_alipay_dict'):
                params['conv_plan_name'] = self.conv_plan_name.to_alipay_dict()
            else:
                params['conv_plan_name'] = self.conv_plan_name
        if self.entity_name:
            if hasattr(self.entity_name, 'to_alipay_dict'):
                params['entity_name'] = self.entity_name.to_alipay_dict()
            else:
                params['entity_name'] = self.entity_name
        if self.entity_no:
            if hasattr(self.entity_no, 'to_alipay_dict'):
                params['entity_no'] = self.entity_no.to_alipay_dict()
            else:
                params['entity_no'] = self.entity_no
        if self.entity_out_item_id:
            if hasattr(self.entity_out_item_id, 'to_alipay_dict'):
                params['entity_out_item_id'] = self.entity_out_item_id.to_alipay_dict()
            else:
                params['entity_out_item_id'] = self.entity_out_item_id
        if self.primary_conv_type:
            if hasattr(self.primary_conv_type, 'to_alipay_dict'):
                params['primary_conv_type'] = self.primary_conv_type.to_alipay_dict()
            else:
                params['primary_conv_type'] = self.primary_conv_type
        if self.primary_conv_type_code:
            if hasattr(self.primary_conv_type_code, 'to_alipay_dict'):
                params['primary_conv_type_code'] = self.primary_conv_type_code.to_alipay_dict()
            else:
                params['primary_conv_type_code'] = self.primary_conv_type_code
        if self.sub_order_no:
            if hasattr(self.sub_order_no, 'to_alipay_dict'):
                params['sub_order_no'] = self.sub_order_no.to_alipay_dict()
            else:
                params['sub_order_no'] = self.sub_order_no
        if self.trade_amount:
            if hasattr(self.trade_amount, 'to_alipay_dict'):
                params['trade_amount'] = self.trade_amount.to_alipay_dict()
            else:
                params['trade_amount'] = self.trade_amount
        if self.trade_date:
            if hasattr(self.trade_date, 'to_alipay_dict'):
                params['trade_date'] = self.trade_date.to_alipay_dict()
            else:
                params['trade_date'] = self.trade_date
        if self.trade_no:
            if hasattr(self.trade_no, 'to_alipay_dict'):
                params['trade_no'] = self.trade_no.to_alipay_dict()
            else:
                params['trade_no'] = self.trade_no
        if self.trade_pay_time:
            if hasattr(self.trade_pay_time, 'to_alipay_dict'):
                params['trade_pay_time'] = self.trade_pay_time.to_alipay_dict()
            else:
                params['trade_pay_time'] = self.trade_pay_time
        if self.trade_pid:
            if hasattr(self.trade_pid, 'to_alipay_dict'):
                params['trade_pid'] = self.trade_pid.to_alipay_dict()
            else:
                params['trade_pid'] = self.trade_pid
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = TmallConvTransDetail()
        if 'clk_date' in d:
            o.clk_date = d['clk_date']
        if 'conv_ad_id' in d:
            o.conv_ad_id = d['conv_ad_id']
        if 'conv_ad_name' in d:
            o.conv_ad_name = d['conv_ad_name']
        if 'conv_group_id' in d:
            o.conv_group_id = d['conv_group_id']
        if 'conv_group_name' in d:
            o.conv_group_name = d['conv_group_name']
        if 'conv_plan_id' in d:
            o.conv_plan_id = d['conv_plan_id']
        if 'conv_plan_name' in d:
            o.conv_plan_name = d['conv_plan_name']
        if 'entity_name' in d:
            o.entity_name = d['entity_name']
        if 'entity_no' in d:
            o.entity_no = d['entity_no']
        if 'entity_out_item_id' in d:
            o.entity_out_item_id = d['entity_out_item_id']
        if 'primary_conv_type' in d:
            o.primary_conv_type = d['primary_conv_type']
        if 'primary_conv_type_code' in d:
            o.primary_conv_type_code = d['primary_conv_type_code']
        if 'sub_order_no' in d:
            o.sub_order_no = d['sub_order_no']
        if 'trade_amount' in d:
            o.trade_amount = d['trade_amount']
        if 'trade_date' in d:
            o.trade_date = d['trade_date']
        if 'trade_no' in d:
            o.trade_no = d['trade_no']
        if 'trade_pay_time' in d:
            o.trade_pay_time = d['trade_pay_time']
        if 'trade_pid' in d:
            o.trade_pid = d['trade_pid']
        return o


