#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *


class RegisterNumberCountDTO(object):

    def __init__(self):
        self._add_number_desc = None
        self._add_number_flag = None
        self._add_number_json = None
        self._agent_support_yjh_flag = None
        self._available_num = None
        self._card_type = None
        self._check_alipay_bind_flag = None
        self._department_id = None
        self._department_name = None
        self._detail_url = None
        self._doctor_id = None
        self._fee = None
        self._hos_name = None
        self._hospital_id = None
        self._isv_code = None
        self._jump_confirm_page_flag = None
        self._jump_isv_page_flag = None
        self._main_hos_unicode = None
        self._number_detail_flag = None
        self._number_ids = None
        self._number_open_time = None
        self._number_seq_nos = None
        self._number_status = None
        self._number_status_desc = None
        self._number_tag_desc = None
        self._period = None
        self._platform_code = None
        self._pre_unit = None
        self._query_notice = None
        self._register_date = None
        self._register_fee_desc = None
        self._register_id = None
        self._register_time = None
        self._schedule_tag_desc = None
        self._sub_hos_unicode = None
        self._unit = None
        self._visit_type = None
        self._visit_type_desc = None

    @property
    def add_number_desc(self):
        return self._add_number_desc

    @add_number_desc.setter
    def add_number_desc(self, value):
        self._add_number_desc = value
    @property
    def add_number_flag(self):
        return self._add_number_flag

    @add_number_flag.setter
    def add_number_flag(self, value):
        self._add_number_flag = value
    @property
    def add_number_json(self):
        return self._add_number_json

    @add_number_json.setter
    def add_number_json(self, value):
        self._add_number_json = value
    @property
    def agent_support_yjh_flag(self):
        return self._agent_support_yjh_flag

    @agent_support_yjh_flag.setter
    def agent_support_yjh_flag(self, value):
        self._agent_support_yjh_flag = value
    @property
    def available_num(self):
        return self._available_num

    @available_num.setter
    def available_num(self, value):
        self._available_num = value
    @property
    def card_type(self):
        return self._card_type

    @card_type.setter
    def card_type(self, value):
        self._card_type = value
    @property
    def check_alipay_bind_flag(self):
        return self._check_alipay_bind_flag

    @check_alipay_bind_flag.setter
    def check_alipay_bind_flag(self, value):
        self._check_alipay_bind_flag = value
    @property
    def department_id(self):
        return self._department_id

    @department_id.setter
    def department_id(self, value):
        self._department_id = value
    @property
    def department_name(self):
        return self._department_name

    @department_name.setter
    def department_name(self, value):
        self._department_name = value
    @property
    def detail_url(self):
        return self._detail_url

    @detail_url.setter
    def detail_url(self, value):
        self._detail_url = value
    @property
    def doctor_id(self):
        return self._doctor_id

    @doctor_id.setter
    def doctor_id(self, value):
        self._doctor_id = value
    @property
    def fee(self):
        return self._fee

    @fee.setter
    def fee(self, value):
        self._fee = value
    @property
    def hos_name(self):
        return self._hos_name

    @hos_name.setter
    def hos_name(self, value):
        self._hos_name = value
    @property
    def hospital_id(self):
        return self._hospital_id

    @hospital_id.setter
    def hospital_id(self, value):
        self._hospital_id = value
    @property
    def isv_code(self):
        return self._isv_code

    @isv_code.setter
    def isv_code(self, value):
        self._isv_code = value
    @property
    def jump_confirm_page_flag(self):
        return self._jump_confirm_page_flag

    @jump_confirm_page_flag.setter
    def jump_confirm_page_flag(self, value):
        self._jump_confirm_page_flag = value
    @property
    def jump_isv_page_flag(self):
        return self._jump_isv_page_flag

    @jump_isv_page_flag.setter
    def jump_isv_page_flag(self, value):
        self._jump_isv_page_flag = value
    @property
    def main_hos_unicode(self):
        return self._main_hos_unicode

    @main_hos_unicode.setter
    def main_hos_unicode(self, value):
        self._main_hos_unicode = value
    @property
    def number_detail_flag(self):
        return self._number_detail_flag

    @number_detail_flag.setter
    def number_detail_flag(self, value):
        self._number_detail_flag = value
    @property
    def number_ids(self):
        return self._number_ids

    @number_ids.setter
    def number_ids(self, value):
        if isinstance(value, list):
            self._number_ids = list()
            for i in value:
                self._number_ids.append(i)
    @property
    def number_open_time(self):
        return self._number_open_time

    @number_open_time.setter
    def number_open_time(self, value):
        self._number_open_time = value
    @property
    def number_seq_nos(self):
        return self._number_seq_nos

    @number_seq_nos.setter
    def number_seq_nos(self, value):
        if isinstance(value, list):
            self._number_seq_nos = list()
            for i in value:
                self._number_seq_nos.append(i)
    @property
    def number_status(self):
        return self._number_status

    @number_status.setter
    def number_status(self, value):
        self._number_status = value
    @property
    def number_status_desc(self):
        return self._number_status_desc

    @number_status_desc.setter
    def number_status_desc(self, value):
        self._number_status_desc = value
    @property
    def number_tag_desc(self):
        return self._number_tag_desc

    @number_tag_desc.setter
    def number_tag_desc(self, value):
        self._number_tag_desc = value
    @property
    def period(self):
        return self._period

    @period.setter
    def period(self, value):
        self._period = value
    @property
    def platform_code(self):
        return self._platform_code

    @platform_code.setter
    def platform_code(self, value):
        self._platform_code = value
    @property
    def pre_unit(self):
        return self._pre_unit

    @pre_unit.setter
    def pre_unit(self, value):
        self._pre_unit = value
    @property
    def query_notice(self):
        return self._query_notice

    @query_notice.setter
    def query_notice(self, value):
        self._query_notice = value
    @property
    def register_date(self):
        return self._register_date

    @register_date.setter
    def register_date(self, value):
        self._register_date = value
    @property
    def register_fee_desc(self):
        return self._register_fee_desc

    @register_fee_desc.setter
    def register_fee_desc(self, value):
        self._register_fee_desc = value
    @property
    def register_id(self):
        return self._register_id

    @register_id.setter
    def register_id(self, value):
        self._register_id = value
    @property
    def register_time(self):
        return self._register_time

    @register_time.setter
    def register_time(self, value):
        self._register_time = value
    @property
    def schedule_tag_desc(self):
        return self._schedule_tag_desc

    @schedule_tag_desc.setter
    def schedule_tag_desc(self, value):
        self._schedule_tag_desc = value
    @property
    def sub_hos_unicode(self):
        return self._sub_hos_unicode

    @sub_hos_unicode.setter
    def sub_hos_unicode(self, value):
        self._sub_hos_unicode = value
    @property
    def unit(self):
        return self._unit

    @unit.setter
    def unit(self, value):
        self._unit = value
    @property
    def visit_type(self):
        return self._visit_type

    @visit_type.setter
    def visit_type(self, value):
        self._visit_type = value
    @property
    def visit_type_desc(self):
        return self._visit_type_desc

    @visit_type_desc.setter
    def visit_type_desc(self, value):
        self._visit_type_desc = value


    def to_alipay_dict(self):
        params = dict()
        if self.add_number_desc:
            if hasattr(self.add_number_desc, 'to_alipay_dict'):
                params['add_number_desc'] = self.add_number_desc.to_alipay_dict()
            else:
                params['add_number_desc'] = self.add_number_desc
        if self.add_number_flag:
            if hasattr(self.add_number_flag, 'to_alipay_dict'):
                params['add_number_flag'] = self.add_number_flag.to_alipay_dict()
            else:
                params['add_number_flag'] = self.add_number_flag
        if self.add_number_json:
            if hasattr(self.add_number_json, 'to_alipay_dict'):
                params['add_number_json'] = self.add_number_json.to_alipay_dict()
            else:
                params['add_number_json'] = self.add_number_json
        if self.agent_support_yjh_flag:
            if hasattr(self.agent_support_yjh_flag, 'to_alipay_dict'):
                params['agent_support_yjh_flag'] = self.agent_support_yjh_flag.to_alipay_dict()
            else:
                params['agent_support_yjh_flag'] = self.agent_support_yjh_flag
        if self.available_num:
            if hasattr(self.available_num, 'to_alipay_dict'):
                params['available_num'] = self.available_num.to_alipay_dict()
            else:
                params['available_num'] = self.available_num
        if self.card_type:
            if hasattr(self.card_type, 'to_alipay_dict'):
                params['card_type'] = self.card_type.to_alipay_dict()
            else:
                params['card_type'] = self.card_type
        if self.check_alipay_bind_flag:
            if hasattr(self.check_alipay_bind_flag, 'to_alipay_dict'):
                params['check_alipay_bind_flag'] = self.check_alipay_bind_flag.to_alipay_dict()
            else:
                params['check_alipay_bind_flag'] = self.check_alipay_bind_flag
        if self.department_id:
            if hasattr(self.department_id, 'to_alipay_dict'):
                params['department_id'] = self.department_id.to_alipay_dict()
            else:
                params['department_id'] = self.department_id
        if self.department_name:
            if hasattr(self.department_name, 'to_alipay_dict'):
                params['department_name'] = self.department_name.to_alipay_dict()
            else:
                params['department_name'] = self.department_name
        if self.detail_url:
            if hasattr(self.detail_url, 'to_alipay_dict'):
                params['detail_url'] = self.detail_url.to_alipay_dict()
            else:
                params['detail_url'] = self.detail_url
        if self.doctor_id:
            if hasattr(self.doctor_id, 'to_alipay_dict'):
                params['doctor_id'] = self.doctor_id.to_alipay_dict()
            else:
                params['doctor_id'] = self.doctor_id
        if self.fee:
            if hasattr(self.fee, 'to_alipay_dict'):
                params['fee'] = self.fee.to_alipay_dict()
            else:
                params['fee'] = self.fee
        if self.hos_name:
            if hasattr(self.hos_name, 'to_alipay_dict'):
                params['hos_name'] = self.hos_name.to_alipay_dict()
            else:
                params['hos_name'] = self.hos_name
        if self.hospital_id:
            if hasattr(self.hospital_id, 'to_alipay_dict'):
                params['hospital_id'] = self.hospital_id.to_alipay_dict()
            else:
                params['hospital_id'] = self.hospital_id
        if self.isv_code:
            if hasattr(self.isv_code, 'to_alipay_dict'):
                params['isv_code'] = self.isv_code.to_alipay_dict()
            else:
                params['isv_code'] = self.isv_code
        if self.jump_confirm_page_flag:
            if hasattr(self.jump_confirm_page_flag, 'to_alipay_dict'):
                params['jump_confirm_page_flag'] = self.jump_confirm_page_flag.to_alipay_dict()
            else:
                params['jump_confirm_page_flag'] = self.jump_confirm_page_flag
        if self.jump_isv_page_flag:
            if hasattr(self.jump_isv_page_flag, 'to_alipay_dict'):
                params['jump_isv_page_flag'] = self.jump_isv_page_flag.to_alipay_dict()
            else:
                params['jump_isv_page_flag'] = self.jump_isv_page_flag
        if self.main_hos_unicode:
            if hasattr(self.main_hos_unicode, 'to_alipay_dict'):
                params['main_hos_unicode'] = self.main_hos_unicode.to_alipay_dict()
            else:
                params['main_hos_unicode'] = self.main_hos_unicode
        if self.number_detail_flag:
            if hasattr(self.number_detail_flag, 'to_alipay_dict'):
                params['number_detail_flag'] = self.number_detail_flag.to_alipay_dict()
            else:
                params['number_detail_flag'] = self.number_detail_flag
        if self.number_ids:
            if isinstance(self.number_ids, list):
                for i in range(0, len(self.number_ids)):
                    element = self.number_ids[i]
                    if hasattr(element, 'to_alipay_dict'):
                        self.number_ids[i] = element.to_alipay_dict()
            if hasattr(self.number_ids, 'to_alipay_dict'):
                params['number_ids'] = self.number_ids.to_alipay_dict()
            else:
                params['number_ids'] = self.number_ids
        if self.number_open_time:
            if hasattr(self.number_open_time, 'to_alipay_dict'):
                params['number_open_time'] = self.number_open_time.to_alipay_dict()
            else:
                params['number_open_time'] = self.number_open_time
        if self.number_seq_nos:
            if isinstance(self.number_seq_nos, list):
                for i in range(0, len(self.number_seq_nos)):
                    element = self.number_seq_nos[i]
                    if hasattr(element, 'to_alipay_dict'):
                        self.number_seq_nos[i] = element.to_alipay_dict()
            if hasattr(self.number_seq_nos, 'to_alipay_dict'):
                params['number_seq_nos'] = self.number_seq_nos.to_alipay_dict()
            else:
                params['number_seq_nos'] = self.number_seq_nos
        if self.number_status:
            if hasattr(self.number_status, 'to_alipay_dict'):
                params['number_status'] = self.number_status.to_alipay_dict()
            else:
                params['number_status'] = self.number_status
        if self.number_status_desc:
            if hasattr(self.number_status_desc, 'to_alipay_dict'):
                params['number_status_desc'] = self.number_status_desc.to_alipay_dict()
            else:
                params['number_status_desc'] = self.number_status_desc
        if self.number_tag_desc:
            if hasattr(self.number_tag_desc, 'to_alipay_dict'):
                params['number_tag_desc'] = self.number_tag_desc.to_alipay_dict()
            else:
                params['number_tag_desc'] = self.number_tag_desc
        if self.period:
            if hasattr(self.period, 'to_alipay_dict'):
                params['period'] = self.period.to_alipay_dict()
            else:
                params['period'] = self.period
        if self.platform_code:
            if hasattr(self.platform_code, 'to_alipay_dict'):
                params['platform_code'] = self.platform_code.to_alipay_dict()
            else:
                params['platform_code'] = self.platform_code
        if self.pre_unit:
            if hasattr(self.pre_unit, 'to_alipay_dict'):
                params['pre_unit'] = self.pre_unit.to_alipay_dict()
            else:
                params['pre_unit'] = self.pre_unit
        if self.query_notice:
            if hasattr(self.query_notice, 'to_alipay_dict'):
                params['query_notice'] = self.query_notice.to_alipay_dict()
            else:
                params['query_notice'] = self.query_notice
        if self.register_date:
            if hasattr(self.register_date, 'to_alipay_dict'):
                params['register_date'] = self.register_date.to_alipay_dict()
            else:
                params['register_date'] = self.register_date
        if self.register_fee_desc:
            if hasattr(self.register_fee_desc, 'to_alipay_dict'):
                params['register_fee_desc'] = self.register_fee_desc.to_alipay_dict()
            else:
                params['register_fee_desc'] = self.register_fee_desc
        if self.register_id:
            if hasattr(self.register_id, 'to_alipay_dict'):
                params['register_id'] = self.register_id.to_alipay_dict()
            else:
                params['register_id'] = self.register_id
        if self.register_time:
            if hasattr(self.register_time, 'to_alipay_dict'):
                params['register_time'] = self.register_time.to_alipay_dict()
            else:
                params['register_time'] = self.register_time
        if self.schedule_tag_desc:
            if hasattr(self.schedule_tag_desc, 'to_alipay_dict'):
                params['schedule_tag_desc'] = self.schedule_tag_desc.to_alipay_dict()
            else:
                params['schedule_tag_desc'] = self.schedule_tag_desc
        if self.sub_hos_unicode:
            if hasattr(self.sub_hos_unicode, 'to_alipay_dict'):
                params['sub_hos_unicode'] = self.sub_hos_unicode.to_alipay_dict()
            else:
                params['sub_hos_unicode'] = self.sub_hos_unicode
        if self.unit:
            if hasattr(self.unit, 'to_alipay_dict'):
                params['unit'] = self.unit.to_alipay_dict()
            else:
                params['unit'] = self.unit
        if self.visit_type:
            if hasattr(self.visit_type, 'to_alipay_dict'):
                params['visit_type'] = self.visit_type.to_alipay_dict()
            else:
                params['visit_type'] = self.visit_type
        if self.visit_type_desc:
            if hasattr(self.visit_type_desc, 'to_alipay_dict'):
                params['visit_type_desc'] = self.visit_type_desc.to_alipay_dict()
            else:
                params['visit_type_desc'] = self.visit_type_desc
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = RegisterNumberCountDTO()
        if 'add_number_desc' in d:
            o.add_number_desc = d['add_number_desc']
        if 'add_number_flag' in d:
            o.add_number_flag = d['add_number_flag']
        if 'add_number_json' in d:
            o.add_number_json = d['add_number_json']
        if 'agent_support_yjh_flag' in d:
            o.agent_support_yjh_flag = d['agent_support_yjh_flag']
        if 'available_num' in d:
            o.available_num = d['available_num']
        if 'card_type' in d:
            o.card_type = d['card_type']
        if 'check_alipay_bind_flag' in d:
            o.check_alipay_bind_flag = d['check_alipay_bind_flag']
        if 'department_id' in d:
            o.department_id = d['department_id']
        if 'department_name' in d:
            o.department_name = d['department_name']
        if 'detail_url' in d:
            o.detail_url = d['detail_url']
        if 'doctor_id' in d:
            o.doctor_id = d['doctor_id']
        if 'fee' in d:
            o.fee = d['fee']
        if 'hos_name' in d:
            o.hos_name = d['hos_name']
        if 'hospital_id' in d:
            o.hospital_id = d['hospital_id']
        if 'isv_code' in d:
            o.isv_code = d['isv_code']
        if 'jump_confirm_page_flag' in d:
            o.jump_confirm_page_flag = d['jump_confirm_page_flag']
        if 'jump_isv_page_flag' in d:
            o.jump_isv_page_flag = d['jump_isv_page_flag']
        if 'main_hos_unicode' in d:
            o.main_hos_unicode = d['main_hos_unicode']
        if 'number_detail_flag' in d:
            o.number_detail_flag = d['number_detail_flag']
        if 'number_ids' in d:
            o.number_ids = d['number_ids']
        if 'number_open_time' in d:
            o.number_open_time = d['number_open_time']
        if 'number_seq_nos' in d:
            o.number_seq_nos = d['number_seq_nos']
        if 'number_status' in d:
            o.number_status = d['number_status']
        if 'number_status_desc' in d:
            o.number_status_desc = d['number_status_desc']
        if 'number_tag_desc' in d:
            o.number_tag_desc = d['number_tag_desc']
        if 'period' in d:
            o.period = d['period']
        if 'platform_code' in d:
            o.platform_code = d['platform_code']
        if 'pre_unit' in d:
            o.pre_unit = d['pre_unit']
        if 'query_notice' in d:
            o.query_notice = d['query_notice']
        if 'register_date' in d:
            o.register_date = d['register_date']
        if 'register_fee_desc' in d:
            o.register_fee_desc = d['register_fee_desc']
        if 'register_id' in d:
            o.register_id = d['register_id']
        if 'register_time' in d:
            o.register_time = d['register_time']
        if 'schedule_tag_desc' in d:
            o.schedule_tag_desc = d['schedule_tag_desc']
        if 'sub_hos_unicode' in d:
            o.sub_hos_unicode = d['sub_hos_unicode']
        if 'unit' in d:
            o.unit = d['unit']
        if 'visit_type' in d:
            o.visit_type = d['visit_type']
        if 'visit_type_desc' in d:
            o.visit_type_desc = d['visit_type_desc']
        return o


