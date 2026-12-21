#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse
from alipay.aop.api.domain.ChannelShelfStatusInfo import ChannelShelfStatusInfo


class AlipaySocialBaseShortplayChannelshelfSetResponse(AlipayResponse):

    def __init__(self):
        super(AlipaySocialBaseShortplayChannelshelfSetResponse, self).__init__()
        self._album_id = None
        self._channel_status = None

    @property
    def album_id(self):
        return self._album_id

    @album_id.setter
    def album_id(self, value):
        self._album_id = value
    @property
    def channel_status(self):
        return self._channel_status

    @channel_status.setter
    def channel_status(self, value):
        if isinstance(value, list):
            self._channel_status = list()
            for i in value:
                if isinstance(i, ChannelShelfStatusInfo):
                    self._channel_status.append(i)
                else:
                    self._channel_status.append(ChannelShelfStatusInfo.from_alipay_dict(i))

    def parse_response_content(self, response_content):
        response = super(AlipaySocialBaseShortplayChannelshelfSetResponse, self).parse_response_content(response_content)
        if 'album_id' in response:
            self.album_id = response['album_id']
        if 'channel_status' in response:
            self.channel_status = response['channel_status']
