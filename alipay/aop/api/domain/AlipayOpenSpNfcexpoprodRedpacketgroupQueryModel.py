#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class AlipayOpenSpNfcexpoprodRedpacketgroupQueryModel(object):

    def __init__(self):
        self._red_packet_group_id = None

    @property
    def red_packet_group_id(self):
        return self._red_packet_group_id

    @red_packet_group_id.setter
    def red_packet_group_id(self, value):
        self._red_packet_group_id = value


    def to_alipay_dict(self):
        params = dict()
        if self.red_packet_group_id:
            if hasattr(self.red_packet_group_id, 'to_alipay_dict'):
                params['red_packet_group_id'] = self.red_packet_group_id.to_alipay_dict()
            else:
                params['red_packet_group_id'] = self.red_packet_group_id
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AlipayOpenSpNfcexpoprodRedpacketgroupQueryModel()
        if 'red_packet_group_id' in d:
            o.red_packet_group_id = d['red_packet_group_id']
        return o


