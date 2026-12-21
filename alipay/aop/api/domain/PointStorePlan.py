#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *
from alipay.aop.api.domain.PointStorePointValidity import PointStorePointValidity


class PointStorePlan(object):

    def __init__(self):
        self._approved_mall_count = None
        self._end_at = None
        self._matched_mall_count = None
        self._pending_mall_count = None
        self._plan_status = None
        self._point_multiple = None
        self._point_multiple_type = None
        self._point_validity = None
        self._rejected_mall_count = None
        self._scheme_id = None
        self._scheme_name = None
        self._start_at = None
        self._submission_id = None

    @property
    def approved_mall_count(self):
        return self._approved_mall_count

    @approved_mall_count.setter
    def approved_mall_count(self, value):
        self._approved_mall_count = value
    @property
    def end_at(self):
        return self._end_at

    @end_at.setter
    def end_at(self, value):
        self._end_at = value
    @property
    def matched_mall_count(self):
        return self._matched_mall_count

    @matched_mall_count.setter
    def matched_mall_count(self, value):
        self._matched_mall_count = value
    @property
    def pending_mall_count(self):
        return self._pending_mall_count

    @pending_mall_count.setter
    def pending_mall_count(self, value):
        self._pending_mall_count = value
    @property
    def plan_status(self):
        return self._plan_status

    @plan_status.setter
    def plan_status(self, value):
        self._plan_status = value
    @property
    def point_multiple(self):
        return self._point_multiple

    @point_multiple.setter
    def point_multiple(self, value):
        self._point_multiple = value
    @property
    def point_multiple_type(self):
        return self._point_multiple_type

    @point_multiple_type.setter
    def point_multiple_type(self, value):
        self._point_multiple_type = value
    @property
    def point_validity(self):
        return self._point_validity

    @point_validity.setter
    def point_validity(self, value):
        if isinstance(value, PointStorePointValidity):
            self._point_validity = value
        else:
            self._point_validity = PointStorePointValidity.from_alipay_dict(value)
    @property
    def rejected_mall_count(self):
        return self._rejected_mall_count

    @rejected_mall_count.setter
    def rejected_mall_count(self, value):
        self._rejected_mall_count = value
    @property
    def scheme_id(self):
        return self._scheme_id

    @scheme_id.setter
    def scheme_id(self, value):
        self._scheme_id = value
    @property
    def scheme_name(self):
        return self._scheme_name

    @scheme_name.setter
    def scheme_name(self, value):
        self._scheme_name = value
    @property
    def start_at(self):
        return self._start_at

    @start_at.setter
    def start_at(self, value):
        self._start_at = value
    @property
    def submission_id(self):
        return self._submission_id

    @submission_id.setter
    def submission_id(self, value):
        self._submission_id = value


    def to_alipay_dict(self):
        params = dict()
        if self.approved_mall_count:
            if hasattr(self.approved_mall_count, 'to_alipay_dict'):
                params['approved_mall_count'] = self.approved_mall_count.to_alipay_dict()
            else:
                params['approved_mall_count'] = self.approved_mall_count
        if self.end_at:
            if hasattr(self.end_at, 'to_alipay_dict'):
                params['end_at'] = self.end_at.to_alipay_dict()
            else:
                params['end_at'] = self.end_at
        if self.matched_mall_count:
            if hasattr(self.matched_mall_count, 'to_alipay_dict'):
                params['matched_mall_count'] = self.matched_mall_count.to_alipay_dict()
            else:
                params['matched_mall_count'] = self.matched_mall_count
        if self.pending_mall_count:
            if hasattr(self.pending_mall_count, 'to_alipay_dict'):
                params['pending_mall_count'] = self.pending_mall_count.to_alipay_dict()
            else:
                params['pending_mall_count'] = self.pending_mall_count
        if self.plan_status:
            if hasattr(self.plan_status, 'to_alipay_dict'):
                params['plan_status'] = self.plan_status.to_alipay_dict()
            else:
                params['plan_status'] = self.plan_status
        if self.point_multiple:
            if hasattr(self.point_multiple, 'to_alipay_dict'):
                params['point_multiple'] = self.point_multiple.to_alipay_dict()
            else:
                params['point_multiple'] = self.point_multiple
        if self.point_multiple_type:
            if hasattr(self.point_multiple_type, 'to_alipay_dict'):
                params['point_multiple_type'] = self.point_multiple_type.to_alipay_dict()
            else:
                params['point_multiple_type'] = self.point_multiple_type
        if self.point_validity:
            if hasattr(self.point_validity, 'to_alipay_dict'):
                params['point_validity'] = self.point_validity.to_alipay_dict()
            else:
                params['point_validity'] = self.point_validity
        if self.rejected_mall_count:
            if hasattr(self.rejected_mall_count, 'to_alipay_dict'):
                params['rejected_mall_count'] = self.rejected_mall_count.to_alipay_dict()
            else:
                params['rejected_mall_count'] = self.rejected_mall_count
        if self.scheme_id:
            if hasattr(self.scheme_id, 'to_alipay_dict'):
                params['scheme_id'] = self.scheme_id.to_alipay_dict()
            else:
                params['scheme_id'] = self.scheme_id
        if self.scheme_name:
            if hasattr(self.scheme_name, 'to_alipay_dict'):
                params['scheme_name'] = self.scheme_name.to_alipay_dict()
            else:
                params['scheme_name'] = self.scheme_name
        if self.start_at:
            if hasattr(self.start_at, 'to_alipay_dict'):
                params['start_at'] = self.start_at.to_alipay_dict()
            else:
                params['start_at'] = self.start_at
        if self.submission_id:
            if hasattr(self.submission_id, 'to_alipay_dict'):
                params['submission_id'] = self.submission_id.to_alipay_dict()
            else:
                params['submission_id'] = self.submission_id
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = PointStorePlan()
        if 'approved_mall_count' in d:
            o.approved_mall_count = d['approved_mall_count']
        if 'end_at' in d:
            o.end_at = d['end_at']
        if 'matched_mall_count' in d:
            o.matched_mall_count = d['matched_mall_count']
        if 'pending_mall_count' in d:
            o.pending_mall_count = d['pending_mall_count']
        if 'plan_status' in d:
            o.plan_status = d['plan_status']
        if 'point_multiple' in d:
            o.point_multiple = d['point_multiple']
        if 'point_multiple_type' in d:
            o.point_multiple_type = d['point_multiple_type']
        if 'point_validity' in d:
            o.point_validity = d['point_validity']
        if 'rejected_mall_count' in d:
            o.rejected_mall_count = d['rejected_mall_count']
        if 'scheme_id' in d:
            o.scheme_id = d['scheme_id']
        if 'scheme_name' in d:
            o.scheme_name = d['scheme_name']
        if 'start_at' in d:
            o.start_at = d['start_at']
        if 'submission_id' in d:
            o.submission_id = d['submission_id']
        return o


