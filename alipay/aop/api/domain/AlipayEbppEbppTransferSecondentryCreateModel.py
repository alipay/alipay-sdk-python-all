#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class AlipayEbppEbppTransferSecondentryCreateModel(object):

    def __init__(self):
        self._acquiring_product = None
        self._acquiring_rate = None
        self._entry_date = None
        self._entry_success_date = None
        self._ext_info = None
        self._overall_rate = None
        self._property_name = None
        self._property_pid = None
        self._request_id = None
        self._scene = None
        self._secondproperty_name = None
        self._secondproperty_pid = None
        self._secondproperty_smid = None
        self._service_rate = None
        self._serviceprovide_name = None
        self._serviceprovide_pid = None

    @property
    def acquiring_product(self):
        return self._acquiring_product

    @acquiring_product.setter
    def acquiring_product(self, value):
        self._acquiring_product = value
    @property
    def acquiring_rate(self):
        return self._acquiring_rate

    @acquiring_rate.setter
    def acquiring_rate(self, value):
        self._acquiring_rate = value
    @property
    def entry_date(self):
        return self._entry_date

    @entry_date.setter
    def entry_date(self, value):
        self._entry_date = value
    @property
    def entry_success_date(self):
        return self._entry_success_date

    @entry_success_date.setter
    def entry_success_date(self, value):
        self._entry_success_date = value
    @property
    def ext_info(self):
        return self._ext_info

    @ext_info.setter
    def ext_info(self, value):
        self._ext_info = value
    @property
    def overall_rate(self):
        return self._overall_rate

    @overall_rate.setter
    def overall_rate(self, value):
        self._overall_rate = value
    @property
    def property_name(self):
        return self._property_name

    @property_name.setter
    def property_name(self, value):
        self._property_name = value
    @property
    def property_pid(self):
        return self._property_pid

    @property_pid.setter
    def property_pid(self, value):
        self._property_pid = value
    @property
    def request_id(self):
        return self._request_id

    @request_id.setter
    def request_id(self, value):
        self._request_id = value
    @property
    def scene(self):
        return self._scene

    @scene.setter
    def scene(self, value):
        self._scene = value
    @property
    def secondproperty_name(self):
        return self._secondproperty_name

    @secondproperty_name.setter
    def secondproperty_name(self, value):
        self._secondproperty_name = value
    @property
    def secondproperty_pid(self):
        return self._secondproperty_pid

    @secondproperty_pid.setter
    def secondproperty_pid(self, value):
        self._secondproperty_pid = value
    @property
    def secondproperty_smid(self):
        return self._secondproperty_smid

    @secondproperty_smid.setter
    def secondproperty_smid(self, value):
        self._secondproperty_smid = value
    @property
    def service_rate(self):
        return self._service_rate

    @service_rate.setter
    def service_rate(self, value):
        self._service_rate = value
    @property
    def serviceprovide_name(self):
        return self._serviceprovide_name

    @serviceprovide_name.setter
    def serviceprovide_name(self, value):
        self._serviceprovide_name = value
    @property
    def serviceprovide_pid(self):
        return self._serviceprovide_pid

    @serviceprovide_pid.setter
    def serviceprovide_pid(self, value):
        self._serviceprovide_pid = value


    def to_alipay_dict(self):
        params = dict()
        if self.acquiring_product:
            if hasattr(self.acquiring_product, 'to_alipay_dict'):
                params['acquiring_product'] = self.acquiring_product.to_alipay_dict()
            else:
                params['acquiring_product'] = self.acquiring_product
        if self.acquiring_rate:
            if hasattr(self.acquiring_rate, 'to_alipay_dict'):
                params['acquiring_rate'] = self.acquiring_rate.to_alipay_dict()
            else:
                params['acquiring_rate'] = self.acquiring_rate
        if self.entry_date:
            if hasattr(self.entry_date, 'to_alipay_dict'):
                params['entry_date'] = self.entry_date.to_alipay_dict()
            else:
                params['entry_date'] = self.entry_date
        if self.entry_success_date:
            if hasattr(self.entry_success_date, 'to_alipay_dict'):
                params['entry_success_date'] = self.entry_success_date.to_alipay_dict()
            else:
                params['entry_success_date'] = self.entry_success_date
        if self.ext_info:
            if hasattr(self.ext_info, 'to_alipay_dict'):
                params['ext_info'] = self.ext_info.to_alipay_dict()
            else:
                params['ext_info'] = self.ext_info
        if self.overall_rate:
            if hasattr(self.overall_rate, 'to_alipay_dict'):
                params['overall_rate'] = self.overall_rate.to_alipay_dict()
            else:
                params['overall_rate'] = self.overall_rate
        if self.property_name:
            if hasattr(self.property_name, 'to_alipay_dict'):
                params['property_name'] = self.property_name.to_alipay_dict()
            else:
                params['property_name'] = self.property_name
        if self.property_pid:
            if hasattr(self.property_pid, 'to_alipay_dict'):
                params['property_pid'] = self.property_pid.to_alipay_dict()
            else:
                params['property_pid'] = self.property_pid
        if self.request_id:
            if hasattr(self.request_id, 'to_alipay_dict'):
                params['request_id'] = self.request_id.to_alipay_dict()
            else:
                params['request_id'] = self.request_id
        if self.scene:
            if hasattr(self.scene, 'to_alipay_dict'):
                params['scene'] = self.scene.to_alipay_dict()
            else:
                params['scene'] = self.scene
        if self.secondproperty_name:
            if hasattr(self.secondproperty_name, 'to_alipay_dict'):
                params['secondproperty_name'] = self.secondproperty_name.to_alipay_dict()
            else:
                params['secondproperty_name'] = self.secondproperty_name
        if self.secondproperty_pid:
            if hasattr(self.secondproperty_pid, 'to_alipay_dict'):
                params['secondproperty_pid'] = self.secondproperty_pid.to_alipay_dict()
            else:
                params['secondproperty_pid'] = self.secondproperty_pid
        if self.secondproperty_smid:
            if hasattr(self.secondproperty_smid, 'to_alipay_dict'):
                params['secondproperty_smid'] = self.secondproperty_smid.to_alipay_dict()
            else:
                params['secondproperty_smid'] = self.secondproperty_smid
        if self.service_rate:
            if hasattr(self.service_rate, 'to_alipay_dict'):
                params['service_rate'] = self.service_rate.to_alipay_dict()
            else:
                params['service_rate'] = self.service_rate
        if self.serviceprovide_name:
            if hasattr(self.serviceprovide_name, 'to_alipay_dict'):
                params['serviceprovide_name'] = self.serviceprovide_name.to_alipay_dict()
            else:
                params['serviceprovide_name'] = self.serviceprovide_name
        if self.serviceprovide_pid:
            if hasattr(self.serviceprovide_pid, 'to_alipay_dict'):
                params['serviceprovide_pid'] = self.serviceprovide_pid.to_alipay_dict()
            else:
                params['serviceprovide_pid'] = self.serviceprovide_pid
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AlipayEbppEbppTransferSecondentryCreateModel()
        if 'acquiring_product' in d:
            o.acquiring_product = d['acquiring_product']
        if 'acquiring_rate' in d:
            o.acquiring_rate = d['acquiring_rate']
        if 'entry_date' in d:
            o.entry_date = d['entry_date']
        if 'entry_success_date' in d:
            o.entry_success_date = d['entry_success_date']
        if 'ext_info' in d:
            o.ext_info = d['ext_info']
        if 'overall_rate' in d:
            o.overall_rate = d['overall_rate']
        if 'property_name' in d:
            o.property_name = d['property_name']
        if 'property_pid' in d:
            o.property_pid = d['property_pid']
        if 'request_id' in d:
            o.request_id = d['request_id']
        if 'scene' in d:
            o.scene = d['scene']
        if 'secondproperty_name' in d:
            o.secondproperty_name = d['secondproperty_name']
        if 'secondproperty_pid' in d:
            o.secondproperty_pid = d['secondproperty_pid']
        if 'secondproperty_smid' in d:
            o.secondproperty_smid = d['secondproperty_smid']
        if 'service_rate' in d:
            o.service_rate = d['service_rate']
        if 'serviceprovide_name' in d:
            o.serviceprovide_name = d['serviceprovide_name']
        if 'serviceprovide_pid' in d:
            o.serviceprovide_pid = d['serviceprovide_pid']
        return o


