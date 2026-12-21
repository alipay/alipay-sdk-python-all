#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class AlipayCommerceAcommunicationDistributionBroadbandCreateModel(object):

    def __init__(self):
        self._active_id = None
        self._active_name = None
        self._address_detail = None
        self._cert_name = None
        self._cert_no = None
        self._channel = None
        self._city_code = None
        self._contact_phone_number = None
        self._developer_id = None
        self._district_code = None
        self._order_id = None
        self._province_code = None
        self._scene = None
        self._sms_code = None
        self._supplier_pid = None

    @property
    def active_id(self):
        return self._active_id

    @active_id.setter
    def active_id(self, value):
        self._active_id = value
    @property
    def active_name(self):
        return self._active_name

    @active_name.setter
    def active_name(self, value):
        self._active_name = value
    @property
    def address_detail(self):
        return self._address_detail

    @address_detail.setter
    def address_detail(self, value):
        self._address_detail = value
    @property
    def cert_name(self):
        return self._cert_name

    @cert_name.setter
    def cert_name(self, value):
        self._cert_name = value
    @property
    def cert_no(self):
        return self._cert_no

    @cert_no.setter
    def cert_no(self, value):
        self._cert_no = value
    @property
    def channel(self):
        return self._channel

    @channel.setter
    def channel(self, value):
        self._channel = value
    @property
    def city_code(self):
        return self._city_code

    @city_code.setter
    def city_code(self, value):
        self._city_code = value
    @property
    def contact_phone_number(self):
        return self._contact_phone_number

    @contact_phone_number.setter
    def contact_phone_number(self, value):
        self._contact_phone_number = value
    @property
    def developer_id(self):
        return self._developer_id

    @developer_id.setter
    def developer_id(self, value):
        self._developer_id = value
    @property
    def district_code(self):
        return self._district_code

    @district_code.setter
    def district_code(self, value):
        self._district_code = value
    @property
    def order_id(self):
        return self._order_id

    @order_id.setter
    def order_id(self, value):
        self._order_id = value
    @property
    def province_code(self):
        return self._province_code

    @province_code.setter
    def province_code(self, value):
        self._province_code = value
    @property
    def scene(self):
        return self._scene

    @scene.setter
    def scene(self, value):
        self._scene = value
    @property
    def sms_code(self):
        return self._sms_code

    @sms_code.setter
    def sms_code(self, value):
        self._sms_code = value
    @property
    def supplier_pid(self):
        return self._supplier_pid

    @supplier_pid.setter
    def supplier_pid(self, value):
        self._supplier_pid = value


    def to_alipay_dict(self):
        params = dict()
        if self.active_id:
            if hasattr(self.active_id, 'to_alipay_dict'):
                params['active_id'] = self.active_id.to_alipay_dict()
            else:
                params['active_id'] = self.active_id
        if self.active_name:
            if hasattr(self.active_name, 'to_alipay_dict'):
                params['active_name'] = self.active_name.to_alipay_dict()
            else:
                params['active_name'] = self.active_name
        if self.address_detail:
            if hasattr(self.address_detail, 'to_alipay_dict'):
                params['address_detail'] = self.address_detail.to_alipay_dict()
            else:
                params['address_detail'] = self.address_detail
        if self.cert_name:
            if hasattr(self.cert_name, 'to_alipay_dict'):
                params['cert_name'] = self.cert_name.to_alipay_dict()
            else:
                params['cert_name'] = self.cert_name
        if self.cert_no:
            if hasattr(self.cert_no, 'to_alipay_dict'):
                params['cert_no'] = self.cert_no.to_alipay_dict()
            else:
                params['cert_no'] = self.cert_no
        if self.channel:
            if hasattr(self.channel, 'to_alipay_dict'):
                params['channel'] = self.channel.to_alipay_dict()
            else:
                params['channel'] = self.channel
        if self.city_code:
            if hasattr(self.city_code, 'to_alipay_dict'):
                params['city_code'] = self.city_code.to_alipay_dict()
            else:
                params['city_code'] = self.city_code
        if self.contact_phone_number:
            if hasattr(self.contact_phone_number, 'to_alipay_dict'):
                params['contact_phone_number'] = self.contact_phone_number.to_alipay_dict()
            else:
                params['contact_phone_number'] = self.contact_phone_number
        if self.developer_id:
            if hasattr(self.developer_id, 'to_alipay_dict'):
                params['developer_id'] = self.developer_id.to_alipay_dict()
            else:
                params['developer_id'] = self.developer_id
        if self.district_code:
            if hasattr(self.district_code, 'to_alipay_dict'):
                params['district_code'] = self.district_code.to_alipay_dict()
            else:
                params['district_code'] = self.district_code
        if self.order_id:
            if hasattr(self.order_id, 'to_alipay_dict'):
                params['order_id'] = self.order_id.to_alipay_dict()
            else:
                params['order_id'] = self.order_id
        if self.province_code:
            if hasattr(self.province_code, 'to_alipay_dict'):
                params['province_code'] = self.province_code.to_alipay_dict()
            else:
                params['province_code'] = self.province_code
        if self.scene:
            if hasattr(self.scene, 'to_alipay_dict'):
                params['scene'] = self.scene.to_alipay_dict()
            else:
                params['scene'] = self.scene
        if self.sms_code:
            if hasattr(self.sms_code, 'to_alipay_dict'):
                params['sms_code'] = self.sms_code.to_alipay_dict()
            else:
                params['sms_code'] = self.sms_code
        if self.supplier_pid:
            if hasattr(self.supplier_pid, 'to_alipay_dict'):
                params['supplier_pid'] = self.supplier_pid.to_alipay_dict()
            else:
                params['supplier_pid'] = self.supplier_pid
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AlipayCommerceAcommunicationDistributionBroadbandCreateModel()
        if 'active_id' in d:
            o.active_id = d['active_id']
        if 'active_name' in d:
            o.active_name = d['active_name']
        if 'address_detail' in d:
            o.address_detail = d['address_detail']
        if 'cert_name' in d:
            o.cert_name = d['cert_name']
        if 'cert_no' in d:
            o.cert_no = d['cert_no']
        if 'channel' in d:
            o.channel = d['channel']
        if 'city_code' in d:
            o.city_code = d['city_code']
        if 'contact_phone_number' in d:
            o.contact_phone_number = d['contact_phone_number']
        if 'developer_id' in d:
            o.developer_id = d['developer_id']
        if 'district_code' in d:
            o.district_code = d['district_code']
        if 'order_id' in d:
            o.order_id = d['order_id']
        if 'province_code' in d:
            o.province_code = d['province_code']
        if 'scene' in d:
            o.scene = d['scene']
        if 'sms_code' in d:
            o.sms_code = d['sms_code']
        if 'supplier_pid' in d:
            o.supplier_pid = d['supplier_pid']
        return o


