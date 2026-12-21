#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class AlipayCommerceTransportCrowdidentitySendModel(object):

    def __init__(self):
        self._auth_provider = None
        self._card_no = None
        self._card_type = None
        self._encrypted_id_card_no = None
        self._identification_type = None
        self._open_id = None
        self._operate_type = None
        self._trans_app_id = None
        self._trans_open_id = None
        self._user_id = None

    @property
    def auth_provider(self):
        return self._auth_provider

    @auth_provider.setter
    def auth_provider(self, value):
        self._auth_provider = value
    @property
    def card_no(self):
        return self._card_no

    @card_no.setter
    def card_no(self, value):
        self._card_no = value
    @property
    def card_type(self):
        return self._card_type

    @card_type.setter
    def card_type(self, value):
        self._card_type = value
    @property
    def encrypted_id_card_no(self):
        return self._encrypted_id_card_no

    @encrypted_id_card_no.setter
    def encrypted_id_card_no(self, value):
        self._encrypted_id_card_no = value
    @property
    def identification_type(self):
        return self._identification_type

    @identification_type.setter
    def identification_type(self, value):
        self._identification_type = value
    @property
    def open_id(self):
        return self._open_id

    @open_id.setter
    def open_id(self, value):
        self._open_id = value
    @property
    def operate_type(self):
        return self._operate_type

    @operate_type.setter
    def operate_type(self, value):
        self._operate_type = value
    @property
    def trans_app_id(self):
        return self._trans_app_id

    @trans_app_id.setter
    def trans_app_id(self, value):
        self._trans_app_id = value
    @property
    def trans_open_id(self):
        return self._trans_open_id

    @trans_open_id.setter
    def trans_open_id(self, value):
        self._trans_open_id = value
    @property
    def user_id(self):
        return self._user_id

    @user_id.setter
    def user_id(self, value):
        self._user_id = value


    def to_alipay_dict(self):
        params = dict()
        if self.auth_provider:
            if hasattr(self.auth_provider, 'to_alipay_dict'):
                params['auth_provider'] = self.auth_provider.to_alipay_dict()
            else:
                params['auth_provider'] = self.auth_provider
        if self.card_no:
            if hasattr(self.card_no, 'to_alipay_dict'):
                params['card_no'] = self.card_no.to_alipay_dict()
            else:
                params['card_no'] = self.card_no
        if self.card_type:
            if hasattr(self.card_type, 'to_alipay_dict'):
                params['card_type'] = self.card_type.to_alipay_dict()
            else:
                params['card_type'] = self.card_type
        if self.encrypted_id_card_no:
            if hasattr(self.encrypted_id_card_no, 'to_alipay_dict'):
                params['encrypted_id_card_no'] = self.encrypted_id_card_no.to_alipay_dict()
            else:
                params['encrypted_id_card_no'] = self.encrypted_id_card_no
        if self.identification_type:
            if hasattr(self.identification_type, 'to_alipay_dict'):
                params['identification_type'] = self.identification_type.to_alipay_dict()
            else:
                params['identification_type'] = self.identification_type
        if self.open_id:
            if hasattr(self.open_id, 'to_alipay_dict'):
                params['open_id'] = self.open_id.to_alipay_dict()
            else:
                params['open_id'] = self.open_id
        if self.operate_type:
            if hasattr(self.operate_type, 'to_alipay_dict'):
                params['operate_type'] = self.operate_type.to_alipay_dict()
            else:
                params['operate_type'] = self.operate_type
        if self.trans_app_id:
            if hasattr(self.trans_app_id, 'to_alipay_dict'):
                params['trans_app_id'] = self.trans_app_id.to_alipay_dict()
            else:
                params['trans_app_id'] = self.trans_app_id
        if self.trans_open_id:
            if hasattr(self.trans_open_id, 'to_alipay_dict'):
                params['trans_open_id'] = self.trans_open_id.to_alipay_dict()
            else:
                params['trans_open_id'] = self.trans_open_id
        if self.user_id:
            if hasattr(self.user_id, 'to_alipay_dict'):
                params['user_id'] = self.user_id.to_alipay_dict()
            else:
                params['user_id'] = self.user_id
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AlipayCommerceTransportCrowdidentitySendModel()
        if 'auth_provider' in d:
            o.auth_provider = d['auth_provider']
        if 'card_no' in d:
            o.card_no = d['card_no']
        if 'card_type' in d:
            o.card_type = d['card_type']
        if 'encrypted_id_card_no' in d:
            o.encrypted_id_card_no = d['encrypted_id_card_no']
        if 'identification_type' in d:
            o.identification_type = d['identification_type']
        if 'open_id' in d:
            o.open_id = d['open_id']
        if 'operate_type' in d:
            o.operate_type = d['operate_type']
        if 'trans_app_id' in d:
            o.trans_app_id = d['trans_app_id']
        if 'trans_open_id' in d:
            o.trans_open_id = d['trans_open_id']
        if 'user_id' in d:
            o.user_id = d['user_id']
        return o


