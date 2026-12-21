#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class RedpacketGroupItem(object):

    def __init__(self):
        self._apply_pack_count = None
        self._cards_per_pack = None
        self._charge_mode = None
        self._cover_image_url = None
        self._phb_type = None
        self._theme_code = None

    @property
    def apply_pack_count(self):
        return self._apply_pack_count

    @apply_pack_count.setter
    def apply_pack_count(self, value):
        self._apply_pack_count = value
    @property
    def cards_per_pack(self):
        return self._cards_per_pack

    @cards_per_pack.setter
    def cards_per_pack(self, value):
        self._cards_per_pack = value
    @property
    def charge_mode(self):
        return self._charge_mode

    @charge_mode.setter
    def charge_mode(self, value):
        self._charge_mode = value
    @property
    def cover_image_url(self):
        return self._cover_image_url

    @cover_image_url.setter
    def cover_image_url(self, value):
        self._cover_image_url = value
    @property
    def phb_type(self):
        return self._phb_type

    @phb_type.setter
    def phb_type(self, value):
        self._phb_type = value
    @property
    def theme_code(self):
        return self._theme_code

    @theme_code.setter
    def theme_code(self, value):
        self._theme_code = value


    def to_alipay_dict(self):
        params = dict()
        if self.apply_pack_count:
            if hasattr(self.apply_pack_count, 'to_alipay_dict'):
                params['apply_pack_count'] = self.apply_pack_count.to_alipay_dict()
            else:
                params['apply_pack_count'] = self.apply_pack_count
        if self.cards_per_pack:
            if hasattr(self.cards_per_pack, 'to_alipay_dict'):
                params['cards_per_pack'] = self.cards_per_pack.to_alipay_dict()
            else:
                params['cards_per_pack'] = self.cards_per_pack
        if self.charge_mode:
            if hasattr(self.charge_mode, 'to_alipay_dict'):
                params['charge_mode'] = self.charge_mode.to_alipay_dict()
            else:
                params['charge_mode'] = self.charge_mode
        if self.cover_image_url:
            if hasattr(self.cover_image_url, 'to_alipay_dict'):
                params['cover_image_url'] = self.cover_image_url.to_alipay_dict()
            else:
                params['cover_image_url'] = self.cover_image_url
        if self.phb_type:
            if hasattr(self.phb_type, 'to_alipay_dict'):
                params['phb_type'] = self.phb_type.to_alipay_dict()
            else:
                params['phb_type'] = self.phb_type
        if self.theme_code:
            if hasattr(self.theme_code, 'to_alipay_dict'):
                params['theme_code'] = self.theme_code.to_alipay_dict()
            else:
                params['theme_code'] = self.theme_code
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = RedpacketGroupItem()
        if 'apply_pack_count' in d:
            o.apply_pack_count = d['apply_pack_count']
        if 'cards_per_pack' in d:
            o.cards_per_pack = d['cards_per_pack']
        if 'charge_mode' in d:
            o.charge_mode = d['charge_mode']
        if 'cover_image_url' in d:
            o.cover_image_url = d['cover_image_url']
        if 'phb_type' in d:
            o.phb_type = d['phb_type']
        if 'theme_code' in d:
            o.theme_code = d['theme_code']
        return o


