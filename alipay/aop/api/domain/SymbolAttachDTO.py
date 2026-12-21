#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class SymbolAttachDTO(object):

    def __init__(self):
        self._ex_name = None
        self._issue_start_date = None
        self._listed_status = None
        self._min_applying_price = None
        self._name = None
        self._symbol = None
        self._symbol_code = None
        self._type = None
        self._unit_issue_price = None

    @property
    def ex_name(self):
        return self._ex_name

    @ex_name.setter
    def ex_name(self, value):
        self._ex_name = value
    @property
    def issue_start_date(self):
        return self._issue_start_date

    @issue_start_date.setter
    def issue_start_date(self, value):
        self._issue_start_date = value
    @property
    def listed_status(self):
        return self._listed_status

    @listed_status.setter
    def listed_status(self, value):
        self._listed_status = value
    @property
    def min_applying_price(self):
        return self._min_applying_price

    @min_applying_price.setter
    def min_applying_price(self, value):
        self._min_applying_price = value
    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = value
    @property
    def symbol(self):
        return self._symbol

    @symbol.setter
    def symbol(self, value):
        self._symbol = value
    @property
    def symbol_code(self):
        return self._symbol_code

    @symbol_code.setter
    def symbol_code(self, value):
        self._symbol_code = value
    @property
    def type(self):
        return self._type

    @type.setter
    def type(self, value):
        self._type = value
    @property
    def unit_issue_price(self):
        return self._unit_issue_price

    @unit_issue_price.setter
    def unit_issue_price(self, value):
        self._unit_issue_price = value


    def to_alipay_dict(self):
        params = dict()
        if self.ex_name:
            if hasattr(self.ex_name, 'to_alipay_dict'):
                params['ex_name'] = self.ex_name.to_alipay_dict()
            else:
                params['ex_name'] = self.ex_name
        if self.issue_start_date:
            if hasattr(self.issue_start_date, 'to_alipay_dict'):
                params['issue_start_date'] = self.issue_start_date.to_alipay_dict()
            else:
                params['issue_start_date'] = self.issue_start_date
        if self.listed_status:
            if hasattr(self.listed_status, 'to_alipay_dict'):
                params['listed_status'] = self.listed_status.to_alipay_dict()
            else:
                params['listed_status'] = self.listed_status
        if self.min_applying_price:
            if hasattr(self.min_applying_price, 'to_alipay_dict'):
                params['min_applying_price'] = self.min_applying_price.to_alipay_dict()
            else:
                params['min_applying_price'] = self.min_applying_price
        if self.name:
            if hasattr(self.name, 'to_alipay_dict'):
                params['name'] = self.name.to_alipay_dict()
            else:
                params['name'] = self.name
        if self.symbol:
            if hasattr(self.symbol, 'to_alipay_dict'):
                params['symbol'] = self.symbol.to_alipay_dict()
            else:
                params['symbol'] = self.symbol
        if self.symbol_code:
            if hasattr(self.symbol_code, 'to_alipay_dict'):
                params['symbol_code'] = self.symbol_code.to_alipay_dict()
            else:
                params['symbol_code'] = self.symbol_code
        if self.type:
            if hasattr(self.type, 'to_alipay_dict'):
                params['type'] = self.type.to_alipay_dict()
            else:
                params['type'] = self.type
        if self.unit_issue_price:
            if hasattr(self.unit_issue_price, 'to_alipay_dict'):
                params['unit_issue_price'] = self.unit_issue_price.to_alipay_dict()
            else:
                params['unit_issue_price'] = self.unit_issue_price
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = SymbolAttachDTO()
        if 'ex_name' in d:
            o.ex_name = d['ex_name']
        if 'issue_start_date' in d:
            o.issue_start_date = d['issue_start_date']
        if 'listed_status' in d:
            o.listed_status = d['listed_status']
        if 'min_applying_price' in d:
            o.min_applying_price = d['min_applying_price']
        if 'name' in d:
            o.name = d['name']
        if 'symbol' in d:
            o.symbol = d['symbol']
        if 'symbol_code' in d:
            o.symbol_code = d['symbol_code']
        if 'type' in d:
            o.type = d['type']
        if 'unit_issue_price' in d:
            o.unit_issue_price = d['unit_issue_price']
        return o


