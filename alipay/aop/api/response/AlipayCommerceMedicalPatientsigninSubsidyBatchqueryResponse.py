#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse
from alipay.aop.api.domain.SubsidyActivityInfo import SubsidyActivityInfo


class AlipayCommerceMedicalPatientsigninSubsidyBatchqueryResponse(AlipayResponse):

    def __init__(self):
        super(AlipayCommerceMedicalPatientsigninSubsidyBatchqueryResponse, self).__init__()
        self._subsidy_activity_infos = None

    @property
    def subsidy_activity_infos(self):
        return self._subsidy_activity_infos

    @subsidy_activity_infos.setter
    def subsidy_activity_infos(self, value):
        if isinstance(value, list):
            self._subsidy_activity_infos = list()
            for i in value:
                if isinstance(i, SubsidyActivityInfo):
                    self._subsidy_activity_infos.append(i)
                else:
                    self._subsidy_activity_infos.append(SubsidyActivityInfo.from_alipay_dict(i))

    def parse_response_content(self, response_content):
        response = super(AlipayCommerceMedicalPatientsigninSubsidyBatchqueryResponse, self).parse_response_content(response_content)
        if 'subsidy_activity_infos' in response:
            self.subsidy_activity_infos = response['subsidy_activity_infos']
