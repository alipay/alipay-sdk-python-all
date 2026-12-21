#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse
from alipay.aop.api.domain.CrowdMatchStrategyVO import CrowdMatchStrategyVO


class AlipayUserGameopenpromoCrowdstrategyMatchResponse(AlipayResponse):

    def __init__(self):
        super(AlipayUserGameopenpromoCrowdstrategyMatchResponse, self).__init__()
        self._hit = None
        self._strategy = None

    @property
    def hit(self):
        return self._hit

    @hit.setter
    def hit(self, value):
        self._hit = value
    @property
    def strategy(self):
        return self._strategy

    @strategy.setter
    def strategy(self, value):
        if isinstance(value, CrowdMatchStrategyVO):
            self._strategy = value
        else:
            self._strategy = CrowdMatchStrategyVO.from_alipay_dict(value)

    def parse_response_content(self, response_content):
        response = super(AlipayUserGameopenpromoCrowdstrategyMatchResponse, self).parse_response_content(response_content)
        if 'hit' in response:
            self.hit = response['hit']
        if 'strategy' in response:
            self.strategy = response['strategy']
