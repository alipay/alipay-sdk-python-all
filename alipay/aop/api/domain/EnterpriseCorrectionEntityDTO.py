#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class EnterpriseCorrectionEntityDTO(object):

    def __init__(self):
        self._applicant_account = None
        self._applicant_uid = None
        self._bid = None
        self._cert_no = None
        self._entity_id = None
        self._entity_name = None
        self._issues = None
        self._master_account = None
        self._master_uid = None
        self._org_id = None
        self._org_name = None
        self._owner_account = None
        self._owner_uid = None
        self._record_id = None

    @property
    def applicant_account(self):
        return self._applicant_account

    @applicant_account.setter
    def applicant_account(self, value):
        self._applicant_account = value
    @property
    def applicant_uid(self):
        return self._applicant_uid

    @applicant_uid.setter
    def applicant_uid(self, value):
        self._applicant_uid = value
    @property
    def bid(self):
        return self._bid

    @bid.setter
    def bid(self, value):
        self._bid = value
    @property
    def cert_no(self):
        return self._cert_no

    @cert_no.setter
    def cert_no(self, value):
        self._cert_no = value
    @property
    def entity_id(self):
        return self._entity_id

    @entity_id.setter
    def entity_id(self, value):
        self._entity_id = value
    @property
    def entity_name(self):
        return self._entity_name

    @entity_name.setter
    def entity_name(self, value):
        self._entity_name = value
    @property
    def issues(self):
        return self._issues

    @issues.setter
    def issues(self, value):
        if isinstance(value, list):
            self._issues = list()
            for i in value:
                self._issues.append(i)
    @property
    def master_account(self):
        return self._master_account

    @master_account.setter
    def master_account(self, value):
        self._master_account = value
    @property
    def master_uid(self):
        return self._master_uid

    @master_uid.setter
    def master_uid(self, value):
        self._master_uid = value
    @property
    def org_id(self):
        return self._org_id

    @org_id.setter
    def org_id(self, value):
        self._org_id = value
    @property
    def org_name(self):
        return self._org_name

    @org_name.setter
    def org_name(self, value):
        self._org_name = value
    @property
    def owner_account(self):
        return self._owner_account

    @owner_account.setter
    def owner_account(self, value):
        self._owner_account = value
    @property
    def owner_uid(self):
        return self._owner_uid

    @owner_uid.setter
    def owner_uid(self, value):
        self._owner_uid = value
    @property
    def record_id(self):
        return self._record_id

    @record_id.setter
    def record_id(self, value):
        self._record_id = value


    def to_alipay_dict(self):
        params = dict()
        if self.applicant_account:
            if hasattr(self.applicant_account, 'to_alipay_dict'):
                params['applicant_account'] = self.applicant_account.to_alipay_dict()
            else:
                params['applicant_account'] = self.applicant_account
        if self.applicant_uid:
            if hasattr(self.applicant_uid, 'to_alipay_dict'):
                params['applicant_uid'] = self.applicant_uid.to_alipay_dict()
            else:
                params['applicant_uid'] = self.applicant_uid
        if self.bid:
            if hasattr(self.bid, 'to_alipay_dict'):
                params['bid'] = self.bid.to_alipay_dict()
            else:
                params['bid'] = self.bid
        if self.cert_no:
            if hasattr(self.cert_no, 'to_alipay_dict'):
                params['cert_no'] = self.cert_no.to_alipay_dict()
            else:
                params['cert_no'] = self.cert_no
        if self.entity_id:
            if hasattr(self.entity_id, 'to_alipay_dict'):
                params['entity_id'] = self.entity_id.to_alipay_dict()
            else:
                params['entity_id'] = self.entity_id
        if self.entity_name:
            if hasattr(self.entity_name, 'to_alipay_dict'):
                params['entity_name'] = self.entity_name.to_alipay_dict()
            else:
                params['entity_name'] = self.entity_name
        if self.issues:
            if isinstance(self.issues, list):
                for i in range(0, len(self.issues)):
                    element = self.issues[i]
                    if hasattr(element, 'to_alipay_dict'):
                        self.issues[i] = element.to_alipay_dict()
            if hasattr(self.issues, 'to_alipay_dict'):
                params['issues'] = self.issues.to_alipay_dict()
            else:
                params['issues'] = self.issues
        if self.master_account:
            if hasattr(self.master_account, 'to_alipay_dict'):
                params['master_account'] = self.master_account.to_alipay_dict()
            else:
                params['master_account'] = self.master_account
        if self.master_uid:
            if hasattr(self.master_uid, 'to_alipay_dict'):
                params['master_uid'] = self.master_uid.to_alipay_dict()
            else:
                params['master_uid'] = self.master_uid
        if self.org_id:
            if hasattr(self.org_id, 'to_alipay_dict'):
                params['org_id'] = self.org_id.to_alipay_dict()
            else:
                params['org_id'] = self.org_id
        if self.org_name:
            if hasattr(self.org_name, 'to_alipay_dict'):
                params['org_name'] = self.org_name.to_alipay_dict()
            else:
                params['org_name'] = self.org_name
        if self.owner_account:
            if hasattr(self.owner_account, 'to_alipay_dict'):
                params['owner_account'] = self.owner_account.to_alipay_dict()
            else:
                params['owner_account'] = self.owner_account
        if self.owner_uid:
            if hasattr(self.owner_uid, 'to_alipay_dict'):
                params['owner_uid'] = self.owner_uid.to_alipay_dict()
            else:
                params['owner_uid'] = self.owner_uid
        if self.record_id:
            if hasattr(self.record_id, 'to_alipay_dict'):
                params['record_id'] = self.record_id.to_alipay_dict()
            else:
                params['record_id'] = self.record_id
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = EnterpriseCorrectionEntityDTO()
        if 'applicant_account' in d:
            o.applicant_account = d['applicant_account']
        if 'applicant_uid' in d:
            o.applicant_uid = d['applicant_uid']
        if 'bid' in d:
            o.bid = d['bid']
        if 'cert_no' in d:
            o.cert_no = d['cert_no']
        if 'entity_id' in d:
            o.entity_id = d['entity_id']
        if 'entity_name' in d:
            o.entity_name = d['entity_name']
        if 'issues' in d:
            o.issues = d['issues']
        if 'master_account' in d:
            o.master_account = d['master_account']
        if 'master_uid' in d:
            o.master_uid = d['master_uid']
        if 'org_id' in d:
            o.org_id = d['org_id']
        if 'org_name' in d:
            o.org_name = d['org_name']
        if 'owner_account' in d:
            o.owner_account = d['owner_account']
        if 'owner_uid' in d:
            o.owner_uid = d['owner_uid']
        if 'record_id' in d:
            o.record_id = d['record_id']
        return o


