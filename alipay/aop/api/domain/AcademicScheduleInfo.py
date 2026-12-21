#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class AcademicScheduleInfo(object):

    def __init__(self):
        self._class_no = None
        self._created_at = None
        self._day_of_week = None
        self._period_list = None
        self._place_id = None
        self._schedule_id = None
        self._updated_at = None
        self._week_list = None

    @property
    def class_no(self):
        return self._class_no

    @class_no.setter
    def class_no(self, value):
        self._class_no = value
    @property
    def created_at(self):
        return self._created_at

    @created_at.setter
    def created_at(self, value):
        self._created_at = value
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
    def schedule_id(self):
        return self._schedule_id

    @schedule_id.setter
    def schedule_id(self, value):
        self._schedule_id = value
    @property
    def updated_at(self):
        return self._updated_at

    @updated_at.setter
    def updated_at(self, value):
        self._updated_at = value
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
        if self.created_at:
            if hasattr(self.created_at, 'to_alipay_dict'):
                params['created_at'] = self.created_at.to_alipay_dict()
            else:
                params['created_at'] = self.created_at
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
        if self.schedule_id:
            if hasattr(self.schedule_id, 'to_alipay_dict'):
                params['schedule_id'] = self.schedule_id.to_alipay_dict()
            else:
                params['schedule_id'] = self.schedule_id
        if self.updated_at:
            if hasattr(self.updated_at, 'to_alipay_dict'):
                params['updated_at'] = self.updated_at.to_alipay_dict()
            else:
                params['updated_at'] = self.updated_at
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
        o = AcademicScheduleInfo()
        if 'class_no' in d:
            o.class_no = d['class_no']
        if 'created_at' in d:
            o.created_at = d['created_at']
        if 'day_of_week' in d:
            o.day_of_week = d['day_of_week']
        if 'period_list' in d:
            o.period_list = d['period_list']
        if 'place_id' in d:
            o.place_id = d['place_id']
        if 'schedule_id' in d:
            o.schedule_id = d['schedule_id']
        if 'updated_at' in d:
            o.updated_at = d['updated_at']
        if 'week_list' in d:
            o.week_list = d['week_list']
        return o


