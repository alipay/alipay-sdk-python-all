#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class DataProductCrRankInfo(object):

    def __init__(self):
        self._cr_rank = None
        self._cr_rank_title = None

    @property
    def cr_rank(self):
        return self._cr_rank

    @cr_rank.setter
    def cr_rank(self, value):
        self._cr_rank = value
    @property
    def cr_rank_title(self):
        return self._cr_rank_title

    @cr_rank_title.setter
    def cr_rank_title(self, value):
        self._cr_rank_title = value


    def to_alipay_dict(self):
        params = dict()
        if self.cr_rank:
            if hasattr(self.cr_rank, 'to_alipay_dict'):
                params['cr_rank'] = self.cr_rank.to_alipay_dict()
            else:
                params['cr_rank'] = self.cr_rank
        if self.cr_rank_title:
            if hasattr(self.cr_rank_title, 'to_alipay_dict'):
                params['cr_rank_title'] = self.cr_rank_title.to_alipay_dict()
            else:
                params['cr_rank_title'] = self.cr_rank_title
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = DataProductCrRankInfo()
        if 'cr_rank' in d:
            o.cr_rank = d['cr_rank']
        if 'cr_rank_title' in d:
            o.cr_rank_title = d['cr_rank_title']
        return o


