#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse
from alipay.aop.api.domain.EnterpriseCorrectionChangeDTO import EnterpriseCorrectionChangeDTO
from alipay.aop.api.domain.EnterpriseCorrectionEntityDTO import EnterpriseCorrectionEntityDTO


class AnttechOceanbaseEnterpriseCorrectionModifyResponse(AlipayResponse):

    def __init__(self):
        super(AnttechOceanbaseEnterpriseCorrectionModifyResponse, self).__init__()
        self._affected_rows = None
        self._changes = None
        self._entity = None
        self._expires_at = None
        self._operation_id = None
        self._snapshot_token = None
        self._status = None
        self._target_account = None
        self._target_uid = None

    @property
    def affected_rows(self):
        return self._affected_rows

    @affected_rows.setter
    def affected_rows(self, value):
        self._affected_rows = value
    @property
    def changes(self):
        return self._changes

    @changes.setter
    def changes(self, value):
        if isinstance(value, list):
            self._changes = list()
            for i in value:
                if isinstance(i, EnterpriseCorrectionChangeDTO):
                    self._changes.append(i)
                else:
                    self._changes.append(EnterpriseCorrectionChangeDTO.from_alipay_dict(i))
    @property
    def entity(self):
        return self._entity

    @entity.setter
    def entity(self, value):
        if isinstance(value, EnterpriseCorrectionEntityDTO):
            self._entity = value
        else:
            self._entity = EnterpriseCorrectionEntityDTO.from_alipay_dict(value)
    @property
    def expires_at(self):
        return self._expires_at

    @expires_at.setter
    def expires_at(self, value):
        self._expires_at = value
    @property
    def operation_id(self):
        return self._operation_id

    @operation_id.setter
    def operation_id(self, value):
        self._operation_id = value
    @property
    def snapshot_token(self):
        return self._snapshot_token

    @snapshot_token.setter
    def snapshot_token(self, value):
        self._snapshot_token = value
    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        self._status = value
    @property
    def target_account(self):
        return self._target_account

    @target_account.setter
    def target_account(self, value):
        self._target_account = value
    @property
    def target_uid(self):
        return self._target_uid

    @target_uid.setter
    def target_uid(self, value):
        self._target_uid = value

    def parse_response_content(self, response_content):
        response = super(AnttechOceanbaseEnterpriseCorrectionModifyResponse, self).parse_response_content(response_content)
        if 'affected_rows' in response:
            self.affected_rows = response['affected_rows']
        if 'changes' in response:
            self.changes = response['changes']
        if 'entity' in response:
            self.entity = response['entity']
        if 'expires_at' in response:
            self.expires_at = response['expires_at']
        if 'operation_id' in response:
            self.operation_id = response['operation_id']
        if 'snapshot_token' in response:
            self.snapshot_token = response['snapshot_token']
        if 'status' in response:
            self.status = response['status']
        if 'target_account' in response:
            self.target_account = response['target_account']
        if 'target_uid' in response:
            self.target_uid = response['target_uid']
