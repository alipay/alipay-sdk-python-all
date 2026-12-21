#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse
from alipay.aop.api.domain.RedpacketGroupItem import RedpacketGroupItem


class AlipayOpenSpNfcexpoprodRedpacketgroupQueryResponse(AlipayResponse):

    def __init__(self):
        super(AlipayOpenSpNfcexpoprodRedpacketgroupQueryResponse, self).__init__()
        self._specs = None
        self._status = None

    @property
    def specs(self):
        return self._specs

    @specs.setter
    def specs(self, value):
        if isinstance(value, list):
            self._specs = list()
            for i in value:
                if isinstance(i, RedpacketGroupItem):
                    self._specs.append(i)
                else:
                    self._specs.append(RedpacketGroupItem.from_alipay_dict(i))
    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        self._status = value

    def parse_response_content(self, response_content):
        response = super(AlipayOpenSpNfcexpoprodRedpacketgroupQueryResponse, self).parse_response_content(response_content)
        if 'specs' in response:
            self.specs = response['specs']
        if 'status' in response:
            self.status = response['status']
