#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse


class AlipayOpenSpNordermaterialsapplyMaterialsrecordQueryResponse(AlipayResponse):

    def __init__(self):
        super(AlipayOpenSpNordermaterialsapplyMaterialsrecordQueryResponse, self).__init__()
        self._leads_fail_reason = None
        self._leads_status = None
        self._record_id = None
        self._reject_reason = None
        self._remain_retry_count = None
        self._shop_biz_id = None
        self._status = None

    @property
    def leads_fail_reason(self):
        return self._leads_fail_reason

    @leads_fail_reason.setter
    def leads_fail_reason(self, value):
        self._leads_fail_reason = value
    @property
    def leads_status(self):
        return self._leads_status

    @leads_status.setter
    def leads_status(self, value):
        self._leads_status = value
    @property
    def record_id(self):
        return self._record_id

    @record_id.setter
    def record_id(self, value):
        self._record_id = value
    @property
    def reject_reason(self):
        return self._reject_reason

    @reject_reason.setter
    def reject_reason(self, value):
        self._reject_reason = value
    @property
    def remain_retry_count(self):
        return self._remain_retry_count

    @remain_retry_count.setter
    def remain_retry_count(self, value):
        self._remain_retry_count = value
    @property
    def shop_biz_id(self):
        return self._shop_biz_id

    @shop_biz_id.setter
    def shop_biz_id(self, value):
        self._shop_biz_id = value
    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        self._status = value

    def parse_response_content(self, response_content):
        response = super(AlipayOpenSpNordermaterialsapplyMaterialsrecordQueryResponse, self).parse_response_content(response_content)
        if 'leads_fail_reason' in response:
            self.leads_fail_reason = response['leads_fail_reason']
        if 'leads_status' in response:
            self.leads_status = response['leads_status']
        if 'record_id' in response:
            self.record_id = response['record_id']
        if 'reject_reason' in response:
            self.reject_reason = response['reject_reason']
        if 'remain_retry_count' in response:
            self.remain_retry_count = response['remain_retry_count']
        if 'shop_biz_id' in response:
            self.shop_biz_id = response['shop_biz_id']
        if 'status' in response:
            self.status = response['status']
