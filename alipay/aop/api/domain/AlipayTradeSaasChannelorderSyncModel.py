#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *
from alipay.aop.api.domain.SaasChannelOrderCloseInfo import SaasChannelOrderCloseInfo
from alipay.aop.api.domain.SaasChannelOrderPaymentInfo import SaasChannelOrderPaymentInfo
from alipay.aop.api.domain.SaasChannelOrderRefundInfo import SaasChannelOrderRefundInfo


class AlipayTradeSaasChannelorderSyncModel(object):

    def __init__(self):
        self._channel_order_no = None
        self._close_info = None
        self._event_type = None
        self._order_no = None
        self._payment_info = None
        self._refund_info = None
        self._trade_status = None

    @property
    def channel_order_no(self):
        return self._channel_order_no

    @channel_order_no.setter
    def channel_order_no(self, value):
        self._channel_order_no = value
    @property
    def close_info(self):
        return self._close_info

    @close_info.setter
    def close_info(self, value):
        if isinstance(value, SaasChannelOrderCloseInfo):
            self._close_info = value
        else:
            self._close_info = SaasChannelOrderCloseInfo.from_alipay_dict(value)
    @property
    def event_type(self):
        return self._event_type

    @event_type.setter
    def event_type(self, value):
        self._event_type = value
    @property
    def order_no(self):
        return self._order_no

    @order_no.setter
    def order_no(self, value):
        self._order_no = value
    @property
    def payment_info(self):
        return self._payment_info

    @payment_info.setter
    def payment_info(self, value):
        if isinstance(value, SaasChannelOrderPaymentInfo):
            self._payment_info = value
        else:
            self._payment_info = SaasChannelOrderPaymentInfo.from_alipay_dict(value)
    @property
    def refund_info(self):
        return self._refund_info

    @refund_info.setter
    def refund_info(self, value):
        if isinstance(value, SaasChannelOrderRefundInfo):
            self._refund_info = value
        else:
            self._refund_info = SaasChannelOrderRefundInfo.from_alipay_dict(value)
    @property
    def trade_status(self):
        return self._trade_status

    @trade_status.setter
    def trade_status(self, value):
        self._trade_status = value


    def to_alipay_dict(self):
        params = dict()
        if self.channel_order_no:
            if hasattr(self.channel_order_no, 'to_alipay_dict'):
                params['channel_order_no'] = self.channel_order_no.to_alipay_dict()
            else:
                params['channel_order_no'] = self.channel_order_no
        if self.close_info:
            if hasattr(self.close_info, 'to_alipay_dict'):
                params['close_info'] = self.close_info.to_alipay_dict()
            else:
                params['close_info'] = self.close_info
        if self.event_type:
            if hasattr(self.event_type, 'to_alipay_dict'):
                params['event_type'] = self.event_type.to_alipay_dict()
            else:
                params['event_type'] = self.event_type
        if self.order_no:
            if hasattr(self.order_no, 'to_alipay_dict'):
                params['order_no'] = self.order_no.to_alipay_dict()
            else:
                params['order_no'] = self.order_no
        if self.payment_info:
            if hasattr(self.payment_info, 'to_alipay_dict'):
                params['payment_info'] = self.payment_info.to_alipay_dict()
            else:
                params['payment_info'] = self.payment_info
        if self.refund_info:
            if hasattr(self.refund_info, 'to_alipay_dict'):
                params['refund_info'] = self.refund_info.to_alipay_dict()
            else:
                params['refund_info'] = self.refund_info
        if self.trade_status:
            if hasattr(self.trade_status, 'to_alipay_dict'):
                params['trade_status'] = self.trade_status.to_alipay_dict()
            else:
                params['trade_status'] = self.trade_status
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AlipayTradeSaasChannelorderSyncModel()
        if 'channel_order_no' in d:
            o.channel_order_no = d['channel_order_no']
        if 'close_info' in d:
            o.close_info = d['close_info']
        if 'event_type' in d:
            o.event_type = d['event_type']
        if 'order_no' in d:
            o.order_no = d['order_no']
        if 'payment_info' in d:
            o.payment_info = d['payment_info']
        if 'refund_info' in d:
            o.refund_info = d['refund_info']
        if 'trade_status' in d:
            o.trade_status = d['trade_status']
        return o


