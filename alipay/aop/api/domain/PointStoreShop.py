#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class PointStoreShop(object):

    def __init__(self):
        self._mall_id = None
        self._physics_shop_id = None
        self._shop_name = None
        self._store_no = None

    @property
    def mall_id(self):
        return self._mall_id

    @mall_id.setter
    def mall_id(self, value):
        self._mall_id = value
    @property
    def physics_shop_id(self):
        return self._physics_shop_id

    @physics_shop_id.setter
    def physics_shop_id(self, value):
        self._physics_shop_id = value
    @property
    def shop_name(self):
        return self._shop_name

    @shop_name.setter
    def shop_name(self, value):
        self._shop_name = value
    @property
    def store_no(self):
        return self._store_no

    @store_no.setter
    def store_no(self, value):
        self._store_no = value


    def to_alipay_dict(self):
        params = dict()
        if self.mall_id:
            if hasattr(self.mall_id, 'to_alipay_dict'):
                params['mall_id'] = self.mall_id.to_alipay_dict()
            else:
                params['mall_id'] = self.mall_id
        if self.physics_shop_id:
            if hasattr(self.physics_shop_id, 'to_alipay_dict'):
                params['physics_shop_id'] = self.physics_shop_id.to_alipay_dict()
            else:
                params['physics_shop_id'] = self.physics_shop_id
        if self.shop_name:
            if hasattr(self.shop_name, 'to_alipay_dict'):
                params['shop_name'] = self.shop_name.to_alipay_dict()
            else:
                params['shop_name'] = self.shop_name
        if self.store_no:
            if hasattr(self.store_no, 'to_alipay_dict'):
                params['store_no'] = self.store_no.to_alipay_dict()
            else:
                params['store_no'] = self.store_no
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = PointStoreShop()
        if 'mall_id' in d:
            o.mall_id = d['mall_id']
        if 'physics_shop_id' in d:
            o.physics_shop_id = d['physics_shop_id']
        if 'shop_name' in d:
            o.shop_name = d['shop_name']
        if 'store_no' in d:
            o.store_no = d['store_no']
        return o


