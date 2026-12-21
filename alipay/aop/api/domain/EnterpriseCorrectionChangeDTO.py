#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class EnterpriseCorrectionChangeDTO(object):

    def __init__(self):
        self._after = None
        self._before = None
        self._field = None
        self._row_id = None
        self._table_name = None

    @property
    def after(self):
        return self._after

    @after.setter
    def after(self, value):
        self._after = value
    @property
    def before(self):
        return self._before

    @before.setter
    def before(self, value):
        self._before = value
    @property
    def field(self):
        return self._field

    @field.setter
    def field(self, value):
        self._field = value
    @property
    def row_id(self):
        return self._row_id

    @row_id.setter
    def row_id(self, value):
        self._row_id = value
    @property
    def table_name(self):
        return self._table_name

    @table_name.setter
    def table_name(self, value):
        self._table_name = value


    def to_alipay_dict(self):
        params = dict()
        if self.after:
            if hasattr(self.after, 'to_alipay_dict'):
                params['after'] = self.after.to_alipay_dict()
            else:
                params['after'] = self.after
        if self.before:
            if hasattr(self.before, 'to_alipay_dict'):
                params['before'] = self.before.to_alipay_dict()
            else:
                params['before'] = self.before
        if self.field:
            if hasattr(self.field, 'to_alipay_dict'):
                params['field'] = self.field.to_alipay_dict()
            else:
                params['field'] = self.field
        if self.row_id:
            if hasattr(self.row_id, 'to_alipay_dict'):
                params['row_id'] = self.row_id.to_alipay_dict()
            else:
                params['row_id'] = self.row_id
        if self.table_name:
            if hasattr(self.table_name, 'to_alipay_dict'):
                params['table_name'] = self.table_name.to_alipay_dict()
            else:
                params['table_name'] = self.table_name
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = EnterpriseCorrectionChangeDTO()
        if 'after' in d:
            o.after = d['after']
        if 'before' in d:
            o.before = d['before']
        if 'field' in d:
            o.field = d['field']
        if 'row_id' in d:
            o.row_id = d['row_id']
        if 'table_name' in d:
            o.table_name = d['table_name']
        return o


