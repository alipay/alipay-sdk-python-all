#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class AlipayCommerceMedicalHdfhealthteamGetvediojumpurlQueryModel(object):

    def __init__(self):
        self._channel = None
        self._chinfo = None
        self._encrypt_out_patientid = None
        self._encrypt_outuserid = None
        self._entry = None
        self._fulfillment_id = None
        self._hdfuserid = None
        self._inquiry_model = None
        self._patient_id = None
        self._sub_channel = None

    @property
    def channel(self):
        return self._channel

    @channel.setter
    def channel(self, value):
        self._channel = value
    @property
    def chinfo(self):
        return self._chinfo

    @chinfo.setter
    def chinfo(self, value):
        self._chinfo = value
    @property
    def encrypt_out_patientid(self):
        return self._encrypt_out_patientid

    @encrypt_out_patientid.setter
    def encrypt_out_patientid(self, value):
        self._encrypt_out_patientid = value
    @property
    def encrypt_outuserid(self):
        return self._encrypt_outuserid

    @encrypt_outuserid.setter
    def encrypt_outuserid(self, value):
        self._encrypt_outuserid = value
    @property
    def entry(self):
        return self._entry

    @entry.setter
    def entry(self, value):
        self._entry = value
    @property
    def fulfillment_id(self):
        return self._fulfillment_id

    @fulfillment_id.setter
    def fulfillment_id(self, value):
        self._fulfillment_id = value
    @property
    def hdfuserid(self):
        return self._hdfuserid

    @hdfuserid.setter
    def hdfuserid(self, value):
        self._hdfuserid = value
    @property
    def inquiry_model(self):
        return self._inquiry_model

    @inquiry_model.setter
    def inquiry_model(self, value):
        self._inquiry_model = value
    @property
    def patient_id(self):
        return self._patient_id

    @patient_id.setter
    def patient_id(self, value):
        self._patient_id = value
    @property
    def sub_channel(self):
        return self._sub_channel

    @sub_channel.setter
    def sub_channel(self, value):
        self._sub_channel = value


    def to_alipay_dict(self):
        params = dict()
        if self.channel:
            if hasattr(self.channel, 'to_alipay_dict'):
                params['channel'] = self.channel.to_alipay_dict()
            else:
                params['channel'] = self.channel
        if self.chinfo:
            if hasattr(self.chinfo, 'to_alipay_dict'):
                params['chinfo'] = self.chinfo.to_alipay_dict()
            else:
                params['chinfo'] = self.chinfo
        if self.encrypt_out_patientid:
            if hasattr(self.encrypt_out_patientid, 'to_alipay_dict'):
                params['encrypt_out_patientid'] = self.encrypt_out_patientid.to_alipay_dict()
            else:
                params['encrypt_out_patientid'] = self.encrypt_out_patientid
        if self.encrypt_outuserid:
            if hasattr(self.encrypt_outuserid, 'to_alipay_dict'):
                params['encrypt_outuserid'] = self.encrypt_outuserid.to_alipay_dict()
            else:
                params['encrypt_outuserid'] = self.encrypt_outuserid
        if self.entry:
            if hasattr(self.entry, 'to_alipay_dict'):
                params['entry'] = self.entry.to_alipay_dict()
            else:
                params['entry'] = self.entry
        if self.fulfillment_id:
            if hasattr(self.fulfillment_id, 'to_alipay_dict'):
                params['fulfillment_id'] = self.fulfillment_id.to_alipay_dict()
            else:
                params['fulfillment_id'] = self.fulfillment_id
        if self.hdfuserid:
            if hasattr(self.hdfuserid, 'to_alipay_dict'):
                params['hdfuserid'] = self.hdfuserid.to_alipay_dict()
            else:
                params['hdfuserid'] = self.hdfuserid
        if self.inquiry_model:
            if hasattr(self.inquiry_model, 'to_alipay_dict'):
                params['inquiry_model'] = self.inquiry_model.to_alipay_dict()
            else:
                params['inquiry_model'] = self.inquiry_model
        if self.patient_id:
            if hasattr(self.patient_id, 'to_alipay_dict'):
                params['patient_id'] = self.patient_id.to_alipay_dict()
            else:
                params['patient_id'] = self.patient_id
        if self.sub_channel:
            if hasattr(self.sub_channel, 'to_alipay_dict'):
                params['sub_channel'] = self.sub_channel.to_alipay_dict()
            else:
                params['sub_channel'] = self.sub_channel
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AlipayCommerceMedicalHdfhealthteamGetvediojumpurlQueryModel()
        if 'channel' in d:
            o.channel = d['channel']
        if 'chinfo' in d:
            o.chinfo = d['chinfo']
        if 'encrypt_out_patientid' in d:
            o.encrypt_out_patientid = d['encrypt_out_patientid']
        if 'encrypt_outuserid' in d:
            o.encrypt_outuserid = d['encrypt_outuserid']
        if 'entry' in d:
            o.entry = d['entry']
        if 'fulfillment_id' in d:
            o.fulfillment_id = d['fulfillment_id']
        if 'hdfuserid' in d:
            o.hdfuserid = d['hdfuserid']
        if 'inquiry_model' in d:
            o.inquiry_model = d['inquiry_model']
        if 'patient_id' in d:
            o.patient_id = d['patient_id']
        if 'sub_channel' in d:
            o.sub_channel = d['sub_channel']
        return o


