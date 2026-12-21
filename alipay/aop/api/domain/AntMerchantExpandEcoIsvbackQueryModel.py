#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class AntMerchantExpandEcoIsvbackQueryModel(object):

    def __init__(self):
        self._eco_code = None
        self._from_update_date = None
        self._out_order_id = None
        self._page_num = None

    @property
    def eco_code(self):
        return self._eco_code

    @eco_code.setter
    def eco_code(self, value):
        self._eco_code = value
    @property
    def from_update_date(self):
        return self._from_update_date

    @from_update_date.setter
    def from_update_date(self, value):
        self._from_update_date = value
    @property
    def out_order_id(self):
        return self._out_order_id

    @out_order_id.setter
    def out_order_id(self, value):
        self._out_order_id = value
    @property
    def page_num(self):
        return self._page_num

    @page_num.setter
    def page_num(self, value):
        self._page_num = value


    def to_alipay_dict(self):
        params = dict()
        if self.eco_code:
            if hasattr(self.eco_code, 'to_alipay_dict'):
                params['eco_code'] = self.eco_code.to_alipay_dict()
            else:
                params['eco_code'] = self.eco_code
        if self.from_update_date:
            if hasattr(self.from_update_date, 'to_alipay_dict'):
                params['from_update_date'] = self.from_update_date.to_alipay_dict()
            else:
                params['from_update_date'] = self.from_update_date
        if self.out_order_id:
            if hasattr(self.out_order_id, 'to_alipay_dict'):
                params['out_order_id'] = self.out_order_id.to_alipay_dict()
            else:
                params['out_order_id'] = self.out_order_id
        if self.page_num:
            if hasattr(self.page_num, 'to_alipay_dict'):
                params['page_num'] = self.page_num.to_alipay_dict()
            else:
                params['page_num'] = self.page_num
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AntMerchantExpandEcoIsvbackQueryModel()
        if 'eco_code' in d:
            o.eco_code = d['eco_code']
        if 'from_update_date' in d:
            o.from_update_date = d['from_update_date']
        if 'out_order_id' in d:
            o.out_order_id = d['out_order_id']
        if 'page_num' in d:
            o.page_num = d['page_num']
        return o


