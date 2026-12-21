#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse


class AlipayOpenSpNordermaterialsapplyMaterialsrecordBindResponse(AlipayResponse):

    def __init__(self):
        super(AlipayOpenSpNordermaterialsapplyMaterialsrecordBindResponse, self).__init__()
        self._new_shop_biz_id = None

    @property
    def new_shop_biz_id(self):
        return self._new_shop_biz_id

    @new_shop_biz_id.setter
    def new_shop_biz_id(self, value):
        self._new_shop_biz_id = value

    def parse_response_content(self, response_content):
        response = super(AlipayOpenSpNordermaterialsapplyMaterialsrecordBindResponse, self).parse_response_content(response_content)
        if 'new_shop_biz_id' in response:
            self.new_shop_biz_id = response['new_shop_biz_id']
