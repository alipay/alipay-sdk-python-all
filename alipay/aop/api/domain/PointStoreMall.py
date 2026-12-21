#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class PointStoreMall(object):

    def __init__(self):
        self._confirm_status = None
        self._confirmed_at = None
        self._mall_id = None
        self._reject_reason = None

    @property
    def confirm_status(self):
        return self._confirm_status

    @confirm_status.setter
    def confirm_status(self, value):
        self._confirm_status = value
    @property
    def confirmed_at(self):
        return self._confirmed_at

    @confirmed_at.setter
    def confirmed_at(self, value):
        self._confirmed_at = value
    @property
    def mall_id(self):
        return self._mall_id

    @mall_id.setter
    def mall_id(self, value):
        self._mall_id = value
    @property
    def reject_reason(self):
        return self._reject_reason

    @reject_reason.setter
    def reject_reason(self, value):
        self._reject_reason = value


    def to_alipay_dict(self):
        params = dict()
        if self.confirm_status:
            if hasattr(self.confirm_status, 'to_alipay_dict'):
                params['confirm_status'] = self.confirm_status.to_alipay_dict()
            else:
                params['confirm_status'] = self.confirm_status
        if self.confirmed_at:
            if hasattr(self.confirmed_at, 'to_alipay_dict'):
                params['confirmed_at'] = self.confirmed_at.to_alipay_dict()
            else:
                params['confirmed_at'] = self.confirmed_at
        if self.mall_id:
            if hasattr(self.mall_id, 'to_alipay_dict'):
                params['mall_id'] = self.mall_id.to_alipay_dict()
            else:
                params['mall_id'] = self.mall_id
        if self.reject_reason:
            if hasattr(self.reject_reason, 'to_alipay_dict'):
                params['reject_reason'] = self.reject_reason.to_alipay_dict()
            else:
                params['reject_reason'] = self.reject_reason
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = PointStoreMall()
        if 'confirm_status' in d:
            o.confirm_status = d['confirm_status']
        if 'confirmed_at' in d:
            o.confirmed_at = d['confirmed_at']
        if 'mall_id' in d:
            o.mall_id = d['mall_id']
        if 'reject_reason' in d:
            o.reject_reason = d['reject_reason']
        return o


