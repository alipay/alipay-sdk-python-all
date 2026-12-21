#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class AlipayCommerceMedicalActivitySubsidyPayModel(object):

    def __init__(self):
        self._account_open_id = None
        self._amount = None
        self._biz_time = None
        self._camp_id = None
        self._candidate_prize_ids = None
        self._login_id = None
        self._out_biz_no = None
        self._prize_id = None
        self._retry_flag = None
        self._source = None
        self._user_id = None

    @property
    def account_open_id(self):
        return self._account_open_id

    @account_open_id.setter
    def account_open_id(self, value):
        self._account_open_id = value
    @property
    def amount(self):
        return self._amount

    @amount.setter
    def amount(self, value):
        self._amount = value
    @property
    def biz_time(self):
        return self._biz_time

    @biz_time.setter
    def biz_time(self, value):
        self._biz_time = value
    @property
    def camp_id(self):
        return self._camp_id

    @camp_id.setter
    def camp_id(self, value):
        self._camp_id = value
    @property
    def candidate_prize_ids(self):
        return self._candidate_prize_ids

    @candidate_prize_ids.setter
    def candidate_prize_ids(self, value):
        if isinstance(value, list):
            self._candidate_prize_ids = list()
            for i in value:
                self._candidate_prize_ids.append(i)
    @property
    def login_id(self):
        return self._login_id

    @login_id.setter
    def login_id(self, value):
        self._login_id = value
    @property
    def out_biz_no(self):
        return self._out_biz_no

    @out_biz_no.setter
    def out_biz_no(self, value):
        self._out_biz_no = value
    @property
    def prize_id(self):
        return self._prize_id

    @prize_id.setter
    def prize_id(self, value):
        self._prize_id = value
    @property
    def retry_flag(self):
        return self._retry_flag

    @retry_flag.setter
    def retry_flag(self, value):
        self._retry_flag = value
    @property
    def source(self):
        return self._source

    @source.setter
    def source(self, value):
        self._source = value
    @property
    def user_id(self):
        return self._user_id

    @user_id.setter
    def user_id(self, value):
        self._user_id = value


    def to_alipay_dict(self):
        params = dict()
        if self.account_open_id:
            if hasattr(self.account_open_id, 'to_alipay_dict'):
                params['account_open_id'] = self.account_open_id.to_alipay_dict()
            else:
                params['account_open_id'] = self.account_open_id
        if self.amount:
            if hasattr(self.amount, 'to_alipay_dict'):
                params['amount'] = self.amount.to_alipay_dict()
            else:
                params['amount'] = self.amount
        if self.biz_time:
            if hasattr(self.biz_time, 'to_alipay_dict'):
                params['biz_time'] = self.biz_time.to_alipay_dict()
            else:
                params['biz_time'] = self.biz_time
        if self.camp_id:
            if hasattr(self.camp_id, 'to_alipay_dict'):
                params['camp_id'] = self.camp_id.to_alipay_dict()
            else:
                params['camp_id'] = self.camp_id
        if self.candidate_prize_ids:
            if isinstance(self.candidate_prize_ids, list):
                for i in range(0, len(self.candidate_prize_ids)):
                    element = self.candidate_prize_ids[i]
                    if hasattr(element, 'to_alipay_dict'):
                        self.candidate_prize_ids[i] = element.to_alipay_dict()
            if hasattr(self.candidate_prize_ids, 'to_alipay_dict'):
                params['candidate_prize_ids'] = self.candidate_prize_ids.to_alipay_dict()
            else:
                params['candidate_prize_ids'] = self.candidate_prize_ids
        if self.login_id:
            if hasattr(self.login_id, 'to_alipay_dict'):
                params['login_id'] = self.login_id.to_alipay_dict()
            else:
                params['login_id'] = self.login_id
        if self.out_biz_no:
            if hasattr(self.out_biz_no, 'to_alipay_dict'):
                params['out_biz_no'] = self.out_biz_no.to_alipay_dict()
            else:
                params['out_biz_no'] = self.out_biz_no
        if self.prize_id:
            if hasattr(self.prize_id, 'to_alipay_dict'):
                params['prize_id'] = self.prize_id.to_alipay_dict()
            else:
                params['prize_id'] = self.prize_id
        if self.retry_flag:
            if hasattr(self.retry_flag, 'to_alipay_dict'):
                params['retry_flag'] = self.retry_flag.to_alipay_dict()
            else:
                params['retry_flag'] = self.retry_flag
        if self.source:
            if hasattr(self.source, 'to_alipay_dict'):
                params['source'] = self.source.to_alipay_dict()
            else:
                params['source'] = self.source
        if self.user_id:
            if hasattr(self.user_id, 'to_alipay_dict'):
                params['user_id'] = self.user_id.to_alipay_dict()
            else:
                params['user_id'] = self.user_id
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AlipayCommerceMedicalActivitySubsidyPayModel()
        if 'account_open_id' in d:
            o.account_open_id = d['account_open_id']
        if 'amount' in d:
            o.amount = d['amount']
        if 'biz_time' in d:
            o.biz_time = d['biz_time']
        if 'camp_id' in d:
            o.camp_id = d['camp_id']
        if 'candidate_prize_ids' in d:
            o.candidate_prize_ids = d['candidate_prize_ids']
        if 'login_id' in d:
            o.login_id = d['login_id']
        if 'out_biz_no' in d:
            o.out_biz_no = d['out_biz_no']
        if 'prize_id' in d:
            o.prize_id = d['prize_id']
        if 'retry_flag' in d:
            o.retry_flag = d['retry_flag']
        if 'source' in d:
            o.source = d['source']
        if 'user_id' in d:
            o.user_id = d['user_id']
        return o


