#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *
from alipay.aop.api.domain.RightInfo import RightInfo


class SpecialtyDiseasePackage(object):

    def __init__(self):
        self._delivery_method = None
        self._doctor_team_id = None
        self._fulfillment_valid_days = None
        self._items = None
        self._lead_doctor_id = None
        self._order_status = None
        self._pkg_info = None
        self._service_package_desc = None
        self._service_package_id = None
        self._service_package_name = None
        self._service_package_price = None

    @property
    def delivery_method(self):
        return self._delivery_method

    @delivery_method.setter
    def delivery_method(self, value):
        self._delivery_method = value
    @property
    def doctor_team_id(self):
        return self._doctor_team_id

    @doctor_team_id.setter
    def doctor_team_id(self, value):
        self._doctor_team_id = value
    @property
    def fulfillment_valid_days(self):
        return self._fulfillment_valid_days

    @fulfillment_valid_days.setter
    def fulfillment_valid_days(self, value):
        self._fulfillment_valid_days = value
    @property
    def items(self):
        return self._items

    @items.setter
    def items(self, value):
        if isinstance(value, list):
            self._items = list()
            for i in value:
                if isinstance(i, RightInfo):
                    self._items.append(i)
                else:
                    self._items.append(RightInfo.from_alipay_dict(i))
    @property
    def lead_doctor_id(self):
        return self._lead_doctor_id

    @lead_doctor_id.setter
    def lead_doctor_id(self, value):
        self._lead_doctor_id = value
    @property
    def order_status(self):
        return self._order_status

    @order_status.setter
    def order_status(self, value):
        self._order_status = value
    @property
    def pkg_info(self):
        return self._pkg_info

    @pkg_info.setter
    def pkg_info(self, value):
        self._pkg_info = value
    @property
    def service_package_desc(self):
        return self._service_package_desc

    @service_package_desc.setter
    def service_package_desc(self, value):
        self._service_package_desc = value
    @property
    def service_package_id(self):
        return self._service_package_id

    @service_package_id.setter
    def service_package_id(self, value):
        self._service_package_id = value
    @property
    def service_package_name(self):
        return self._service_package_name

    @service_package_name.setter
    def service_package_name(self, value):
        self._service_package_name = value
    @property
    def service_package_price(self):
        return self._service_package_price

    @service_package_price.setter
    def service_package_price(self, value):
        self._service_package_price = value


    def to_alipay_dict(self):
        params = dict()
        if self.delivery_method:
            if hasattr(self.delivery_method, 'to_alipay_dict'):
                params['delivery_method'] = self.delivery_method.to_alipay_dict()
            else:
                params['delivery_method'] = self.delivery_method
        if self.doctor_team_id:
            if hasattr(self.doctor_team_id, 'to_alipay_dict'):
                params['doctor_team_id'] = self.doctor_team_id.to_alipay_dict()
            else:
                params['doctor_team_id'] = self.doctor_team_id
        if self.fulfillment_valid_days:
            if hasattr(self.fulfillment_valid_days, 'to_alipay_dict'):
                params['fulfillment_valid_days'] = self.fulfillment_valid_days.to_alipay_dict()
            else:
                params['fulfillment_valid_days'] = self.fulfillment_valid_days
        if self.items:
            if isinstance(self.items, list):
                for i in range(0, len(self.items)):
                    element = self.items[i]
                    if hasattr(element, 'to_alipay_dict'):
                        self.items[i] = element.to_alipay_dict()
            if hasattr(self.items, 'to_alipay_dict'):
                params['items'] = self.items.to_alipay_dict()
            else:
                params['items'] = self.items
        if self.lead_doctor_id:
            if hasattr(self.lead_doctor_id, 'to_alipay_dict'):
                params['lead_doctor_id'] = self.lead_doctor_id.to_alipay_dict()
            else:
                params['lead_doctor_id'] = self.lead_doctor_id
        if self.order_status:
            if hasattr(self.order_status, 'to_alipay_dict'):
                params['order_status'] = self.order_status.to_alipay_dict()
            else:
                params['order_status'] = self.order_status
        if self.pkg_info:
            if hasattr(self.pkg_info, 'to_alipay_dict'):
                params['pkg_info'] = self.pkg_info.to_alipay_dict()
            else:
                params['pkg_info'] = self.pkg_info
        if self.service_package_desc:
            if hasattr(self.service_package_desc, 'to_alipay_dict'):
                params['service_package_desc'] = self.service_package_desc.to_alipay_dict()
            else:
                params['service_package_desc'] = self.service_package_desc
        if self.service_package_id:
            if hasattr(self.service_package_id, 'to_alipay_dict'):
                params['service_package_id'] = self.service_package_id.to_alipay_dict()
            else:
                params['service_package_id'] = self.service_package_id
        if self.service_package_name:
            if hasattr(self.service_package_name, 'to_alipay_dict'):
                params['service_package_name'] = self.service_package_name.to_alipay_dict()
            else:
                params['service_package_name'] = self.service_package_name
        if self.service_package_price:
            if hasattr(self.service_package_price, 'to_alipay_dict'):
                params['service_package_price'] = self.service_package_price.to_alipay_dict()
            else:
                params['service_package_price'] = self.service_package_price
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = SpecialtyDiseasePackage()
        if 'delivery_method' in d:
            o.delivery_method = d['delivery_method']
        if 'doctor_team_id' in d:
            o.doctor_team_id = d['doctor_team_id']
        if 'fulfillment_valid_days' in d:
            o.fulfillment_valid_days = d['fulfillment_valid_days']
        if 'items' in d:
            o.items = d['items']
        if 'lead_doctor_id' in d:
            o.lead_doctor_id = d['lead_doctor_id']
        if 'order_status' in d:
            o.order_status = d['order_status']
        if 'pkg_info' in d:
            o.pkg_info = d['pkg_info']
        if 'service_package_desc' in d:
            o.service_package_desc = d['service_package_desc']
        if 'service_package_id' in d:
            o.service_package_id = d['service_package_id']
        if 'service_package_name' in d:
            o.service_package_name = d['service_package_name']
        if 'service_package_price' in d:
            o.service_package_price = d['service_package_price']
        return o


