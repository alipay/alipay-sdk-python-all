#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class AlipayOpenSpNordermaterialsapplyMaterialsrecordBindModel(object):

    def __init__(self):
        self._area = None
        self._city = None
        self._detail_address = None
        self._new_shop_biz_id = None
        self._province = None
        self._shop_biz_id = None
        self._shop_id = None
        self._shop_name = None

    @property
    def area(self):
        return self._area

    @area.setter
    def area(self, value):
        self._area = value
    @property
    def city(self):
        return self._city

    @city.setter
    def city(self, value):
        self._city = value
    @property
    def detail_address(self):
        return self._detail_address

    @detail_address.setter
    def detail_address(self, value):
        self._detail_address = value
    @property
    def new_shop_biz_id(self):
        return self._new_shop_biz_id

    @new_shop_biz_id.setter
    def new_shop_biz_id(self, value):
        self._new_shop_biz_id = value
    @property
    def province(self):
        return self._province

    @province.setter
    def province(self, value):
        self._province = value
    @property
    def shop_biz_id(self):
        return self._shop_biz_id

    @shop_biz_id.setter
    def shop_biz_id(self, value):
        self._shop_biz_id = value
    @property
    def shop_id(self):
        return self._shop_id

    @shop_id.setter
    def shop_id(self, value):
        self._shop_id = value
    @property
    def shop_name(self):
        return self._shop_name

    @shop_name.setter
    def shop_name(self, value):
        self._shop_name = value


    def to_alipay_dict(self):
        params = dict()
        if self.area:
            if hasattr(self.area, 'to_alipay_dict'):
                params['area'] = self.area.to_alipay_dict()
            else:
                params['area'] = self.area
        if self.city:
            if hasattr(self.city, 'to_alipay_dict'):
                params['city'] = self.city.to_alipay_dict()
            else:
                params['city'] = self.city
        if self.detail_address:
            if hasattr(self.detail_address, 'to_alipay_dict'):
                params['detail_address'] = self.detail_address.to_alipay_dict()
            else:
                params['detail_address'] = self.detail_address
        if self.new_shop_biz_id:
            if hasattr(self.new_shop_biz_id, 'to_alipay_dict'):
                params['new_shop_biz_id'] = self.new_shop_biz_id.to_alipay_dict()
            else:
                params['new_shop_biz_id'] = self.new_shop_biz_id
        if self.province:
            if hasattr(self.province, 'to_alipay_dict'):
                params['province'] = self.province.to_alipay_dict()
            else:
                params['province'] = self.province
        if self.shop_biz_id:
            if hasattr(self.shop_biz_id, 'to_alipay_dict'):
                params['shop_biz_id'] = self.shop_biz_id.to_alipay_dict()
            else:
                params['shop_biz_id'] = self.shop_biz_id
        if self.shop_id:
            if hasattr(self.shop_id, 'to_alipay_dict'):
                params['shop_id'] = self.shop_id.to_alipay_dict()
            else:
                params['shop_id'] = self.shop_id
        if self.shop_name:
            if hasattr(self.shop_name, 'to_alipay_dict'):
                params['shop_name'] = self.shop_name.to_alipay_dict()
            else:
                params['shop_name'] = self.shop_name
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AlipayOpenSpNordermaterialsapplyMaterialsrecordBindModel()
        if 'area' in d:
            o.area = d['area']
        if 'city' in d:
            o.city = d['city']
        if 'detail_address' in d:
            o.detail_address = d['detail_address']
        if 'new_shop_biz_id' in d:
            o.new_shop_biz_id = d['new_shop_biz_id']
        if 'province' in d:
            o.province = d['province']
        if 'shop_biz_id' in d:
            o.shop_biz_id = d['shop_biz_id']
        if 'shop_id' in d:
            o.shop_id = d['shop_id']
        if 'shop_name' in d:
            o.shop_name = d['shop_name']
        return o


