#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse
from alipay.aop.api.domain.CareeropenbasePrecisionLeadQuotaDetail import CareeropenbasePrecisionLeadQuotaDetail


class AlipayCommerceCareerPrecisionleadQuotaQueryResponse(AlipayResponse):

    def __init__(self):
        super(AlipayCommerceCareerPrecisionleadQuotaQueryResponse, self).__init__()
        self._available_quota = None
        self._quota_details = None
        self._total_quota = None
        self._unavailable_quota = None
        self._used_quota = None

    @property
    def available_quota(self):
        return self._available_quota

    @available_quota.setter
    def available_quota(self, value):
        self._available_quota = value
    @property
    def quota_details(self):
        return self._quota_details

    @quota_details.setter
    def quota_details(self, value):
        if isinstance(value, list):
            self._quota_details = list()
            for i in value:
                if isinstance(i, CareeropenbasePrecisionLeadQuotaDetail):
                    self._quota_details.append(i)
                else:
                    self._quota_details.append(CareeropenbasePrecisionLeadQuotaDetail.from_alipay_dict(i))
    @property
    def total_quota(self):
        return self._total_quota

    @total_quota.setter
    def total_quota(self, value):
        self._total_quota = value
    @property
    def unavailable_quota(self):
        return self._unavailable_quota

    @unavailable_quota.setter
    def unavailable_quota(self, value):
        self._unavailable_quota = value
    @property
    def used_quota(self):
        return self._used_quota

    @used_quota.setter
    def used_quota(self, value):
        self._used_quota = value

    def parse_response_content(self, response_content):
        response = super(AlipayCommerceCareerPrecisionleadQuotaQueryResponse, self).parse_response_content(response_content)
        if 'available_quota' in response:
            self.available_quota = response['available_quota']
        if 'quota_details' in response:
            self.quota_details = response['quota_details']
        if 'total_quota' in response:
            self.total_quota = response['total_quota']
        if 'unavailable_quota' in response:
            self.unavailable_quota = response['unavailable_quota']
        if 'used_quota' in response:
            self.used_quota = response['used_quota']
