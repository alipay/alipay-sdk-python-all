#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class CrowdMatchStrategyVO(object):

    def __init__(self):
        self._conversion_goal = None
        self._description = None
        self._strategy_name = None
        self._strategy_type = None
        self._strategy_type_desc = None
        self._tier_amount = None

    @property
    def conversion_goal(self):
        return self._conversion_goal

    @conversion_goal.setter
    def conversion_goal(self, value):
        self._conversion_goal = value
    @property
    def description(self):
        return self._description

    @description.setter
    def description(self, value):
        self._description = value
    @property
    def strategy_name(self):
        return self._strategy_name

    @strategy_name.setter
    def strategy_name(self, value):
        self._strategy_name = value
    @property
    def strategy_type(self):
        return self._strategy_type

    @strategy_type.setter
    def strategy_type(self, value):
        self._strategy_type = value
    @property
    def strategy_type_desc(self):
        return self._strategy_type_desc

    @strategy_type_desc.setter
    def strategy_type_desc(self, value):
        self._strategy_type_desc = value
    @property
    def tier_amount(self):
        return self._tier_amount

    @tier_amount.setter
    def tier_amount(self, value):
        self._tier_amount = value


    def to_alipay_dict(self):
        params = dict()
        if self.conversion_goal:
            if hasattr(self.conversion_goal, 'to_alipay_dict'):
                params['conversion_goal'] = self.conversion_goal.to_alipay_dict()
            else:
                params['conversion_goal'] = self.conversion_goal
        if self.description:
            if hasattr(self.description, 'to_alipay_dict'):
                params['description'] = self.description.to_alipay_dict()
            else:
                params['description'] = self.description
        if self.strategy_name:
            if hasattr(self.strategy_name, 'to_alipay_dict'):
                params['strategy_name'] = self.strategy_name.to_alipay_dict()
            else:
                params['strategy_name'] = self.strategy_name
        if self.strategy_type:
            if hasattr(self.strategy_type, 'to_alipay_dict'):
                params['strategy_type'] = self.strategy_type.to_alipay_dict()
            else:
                params['strategy_type'] = self.strategy_type
        if self.strategy_type_desc:
            if hasattr(self.strategy_type_desc, 'to_alipay_dict'):
                params['strategy_type_desc'] = self.strategy_type_desc.to_alipay_dict()
            else:
                params['strategy_type_desc'] = self.strategy_type_desc
        if self.tier_amount:
            if hasattr(self.tier_amount, 'to_alipay_dict'):
                params['tier_amount'] = self.tier_amount.to_alipay_dict()
            else:
                params['tier_amount'] = self.tier_amount
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = CrowdMatchStrategyVO()
        if 'conversion_goal' in d:
            o.conversion_goal = d['conversion_goal']
        if 'description' in d:
            o.description = d['description']
        if 'strategy_name' in d:
            o.strategy_name = d['strategy_name']
        if 'strategy_type' in d:
            o.strategy_type = d['strategy_type']
        if 'strategy_type_desc' in d:
            o.strategy_type_desc = d['strategy_type_desc']
        if 'tier_amount' in d:
            o.tier_amount = d['tier_amount']
        return o


