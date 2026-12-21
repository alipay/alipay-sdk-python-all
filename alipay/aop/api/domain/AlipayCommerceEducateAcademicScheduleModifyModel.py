#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class AlipayCommerceEducateAcademicScheduleModifyModel(object):

    def __init__(self):
        self._class_no = None
        self._day_of_week = None
        self._inst_id = None
        self._period_list = None
        self._place_id = None
        self._request_id = None
        self._schedule_id = None
        self._week_list = None

    @property
    def class_no(self):
        return self._class_no

    @class_no.setter
    def class_no(self, value):
        self._class_no = value
    @property
    def day_of_week(self):
        return self._day_of_week

    @day_of_week.setter
    def day_of_week(self, value):
        if isinstance(value, list):
            self._day_of_week = list()
            for i in value:
                self._day_of_week.append(i)
    @property
    def inst_id(self):
        return self._inst_id

    @inst_id.setter
    def inst_id(self, value):
        self._inst_id = value
    @property
    def period_list(self):
        return self._period_list

    @period_list.setter
    def period_list(self, value):
        if isinstance(value, list):
            self._period_list = list()
            for i in value:
                self._period_list.append(i)
    @property
    def place_id(self):
        return self._place_id

    @place_id.setter
    def place_id(self, value):
        self._place_id = value
    @property
    def request_id(self):
        return self._request_id

    @request_id.setter
    def request_id(self, value):
        self._request_id = value
    @property
    def schedule_id(self):
        return self._schedule_id

    @schedule_id.setter
    def schedule_id(self, value):
        self._schedule_id = value
    @property
    def week_list(self):
        return self._week_list

    @week_list.setter
    def week_list(self, value):
        if isinstance(value, list):
            self._week_list = list()
            for i in value:
                self._week_list.append(i)


    def to_alipay_dict(self):
        params = dict()
        if self.class_no:
            if hasattr(self.class_no, 'to_alipay_dict'):
                params['class_no'] = self.class_no.to_alipay_dict()
            else:
                params['class_no'] = self.class_no
        if self.day_of_week:
            if isinstance(self.day_of_week, list):
                for i in range(0, len(self.day_of_week)):
                    element = self.day_of_week[i]
                    if hasattr(element, 'to_alipay_dict'):
                        self.day_of_week[i] = element.to_alipay_dict()
            if hasattr(self.day_of_week, 'to_alipay_dict'):
                params['day_of_week'] = self.day_of_week.to_alipay_dict()
            else:
                params['day_of_week'] = self.day_of_week
        if self.inst_id:
            if hasattr(self.inst_id, 'to_alipay_dict'):
                params['inst_id'] = self.inst_id.to_alipay_dict()
            else:
                params['inst_id'] = self.inst_id
        if self.period_list:
            if isinstance(self.period_list, list):
                for i in range(0, len(self.period_list)):
                    element = self.period_list[i]
                    if hasattr(element, 'to_alipay_dict'):
                        self.period_list[i] = element.to_alipay_dict()
            if hasattr(self.period_list, 'to_alipay_dict'):
                params['period_list'] = self.period_list.to_alipay_dict()
            else:
                params['period_list'] = self.period_list
        if self.place_id:
            if hasattr(self.place_id, 'to_alipay_dict'):
                params['place_id'] = self.place_id.to_alipay_dict()
            else:
                params['place_id'] = self.place_id
        if self.request_id:
            if hasattr(self.request_id, 'to_alipay_dict'):
                params['request_id'] = self.request_id.to_alipay_dict()
            else:
                params['request_id'] = self.request_id
        if self.schedule_id:
            if hasattr(self.schedule_id, 'to_alipay_dict'):
                params['schedule_id'] = self.schedule_id.to_alipay_dict()
            else:
                params['schedule_id'] = self.schedule_id
        if self.week_list:
            if isinstance(self.week_list, list):
                for i in range(0, len(self.week_list)):
                    element = self.week_list[i]
                    if hasattr(element, 'to_alipay_dict'):
                        self.week_list[i] = element.to_alipay_dict()
            if hasattr(self.week_list, 'to_alipay_dict'):
                params['week_list'] = self.week_list.to_alipay_dict()
            else:
                params['week_list'] = self.week_list
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AlipayCommerceEducateAcademicScheduleModifyModel()
        if 'class_no' in d:
            o.class_no = d['class_no']
        if 'day_of_week' in d:
            o.day_of_week = d['day_of_week']
        if 'inst_id' in d:
            o.inst_id = d['inst_id']
        if 'period_list' in d:
            o.period_list = d['period_list']
        if 'place_id' in d:
            o.place_id = d['place_id']
        if 'request_id' in d:
            o.request_id = d['request_id']
        if 'schedule_id' in d:
            o.schedule_id = d['schedule_id']
        if 'week_list' in d:
            o.week_list = d['week_list']
        return o


