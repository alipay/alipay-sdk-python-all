#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *
from alipay.aop.api.domain.GovCaseTemplateInfo import GovCaseTemplateInfo


class AlipayEcoCityserviceGovcaseProgressSyncModel(object):

    def __init__(self):
        self._app_code = None
        self._biz_source = None
        self._cert_name = None
        self._cert_type = None
        self._certificate_number = None
        self._create_time = None
        self._encrypt_type = None
        self._ext_info = None
        self._industry_id = None
        self._institution_code = None
        self._item_code = None
        self._main_status = None
        self._mobile = None
        self._msg_type = None
        self._open_id = None
        self._out_order_no = None
        self._region_code = None
        self._source_trace_id = None
        self._sub_status = None
        self._template_info = None
        self._update_time = None
        self._user_id = None
        self._uuid = None

    @property
    def app_code(self):
        return self._app_code

    @app_code.setter
    def app_code(self, value):
        self._app_code = value
    @property
    def biz_source(self):
        return self._biz_source

    @biz_source.setter
    def biz_source(self, value):
        self._biz_source = value
    @property
    def cert_name(self):
        return self._cert_name

    @cert_name.setter
    def cert_name(self, value):
        self._cert_name = value
    @property
    def cert_type(self):
        return self._cert_type

    @cert_type.setter
    def cert_type(self, value):
        self._cert_type = value
    @property
    def certificate_number(self):
        return self._certificate_number

    @certificate_number.setter
    def certificate_number(self, value):
        self._certificate_number = value
    @property
    def create_time(self):
        return self._create_time

    @create_time.setter
    def create_time(self, value):
        self._create_time = value
    @property
    def encrypt_type(self):
        return self._encrypt_type

    @encrypt_type.setter
    def encrypt_type(self, value):
        self._encrypt_type = value
    @property
    def ext_info(self):
        return self._ext_info

    @ext_info.setter
    def ext_info(self, value):
        self._ext_info = value
    @property
    def industry_id(self):
        return self._industry_id

    @industry_id.setter
    def industry_id(self, value):
        self._industry_id = value
    @property
    def institution_code(self):
        return self._institution_code

    @institution_code.setter
    def institution_code(self, value):
        self._institution_code = value
    @property
    def item_code(self):
        return self._item_code

    @item_code.setter
    def item_code(self, value):
        self._item_code = value
    @property
    def main_status(self):
        return self._main_status

    @main_status.setter
    def main_status(self, value):
        self._main_status = value
    @property
    def mobile(self):
        return self._mobile

    @mobile.setter
    def mobile(self, value):
        self._mobile = value
    @property
    def msg_type(self):
        return self._msg_type

    @msg_type.setter
    def msg_type(self, value):
        self._msg_type = value
    @property
    def open_id(self):
        return self._open_id

    @open_id.setter
    def open_id(self, value):
        self._open_id = value
    @property
    def out_order_no(self):
        return self._out_order_no

    @out_order_no.setter
    def out_order_no(self, value):
        self._out_order_no = value
    @property
    def region_code(self):
        return self._region_code

    @region_code.setter
    def region_code(self, value):
        self._region_code = value
    @property
    def source_trace_id(self):
        return self._source_trace_id

    @source_trace_id.setter
    def source_trace_id(self, value):
        self._source_trace_id = value
    @property
    def sub_status(self):
        return self._sub_status

    @sub_status.setter
    def sub_status(self, value):
        self._sub_status = value
    @property
    def template_info(self):
        return self._template_info

    @template_info.setter
    def template_info(self, value):
        if isinstance(value, GovCaseTemplateInfo):
            self._template_info = value
        else:
            self._template_info = GovCaseTemplateInfo.from_alipay_dict(value)
    @property
    def update_time(self):
        return self._update_time

    @update_time.setter
    def update_time(self, value):
        self._update_time = value
    @property
    def user_id(self):
        return self._user_id

    @user_id.setter
    def user_id(self, value):
        self._user_id = value
    @property
    def uuid(self):
        return self._uuid

    @uuid.setter
    def uuid(self, value):
        self._uuid = value


    def to_alipay_dict(self):
        params = dict()
        if self.app_code:
            if hasattr(self.app_code, 'to_alipay_dict'):
                params['app_code'] = self.app_code.to_alipay_dict()
            else:
                params['app_code'] = self.app_code
        if self.biz_source:
            if hasattr(self.biz_source, 'to_alipay_dict'):
                params['biz_source'] = self.biz_source.to_alipay_dict()
            else:
                params['biz_source'] = self.biz_source
        if self.cert_name:
            if hasattr(self.cert_name, 'to_alipay_dict'):
                params['cert_name'] = self.cert_name.to_alipay_dict()
            else:
                params['cert_name'] = self.cert_name
        if self.cert_type:
            if hasattr(self.cert_type, 'to_alipay_dict'):
                params['cert_type'] = self.cert_type.to_alipay_dict()
            else:
                params['cert_type'] = self.cert_type
        if self.certificate_number:
            if hasattr(self.certificate_number, 'to_alipay_dict'):
                params['certificate_number'] = self.certificate_number.to_alipay_dict()
            else:
                params['certificate_number'] = self.certificate_number
        if self.create_time:
            if hasattr(self.create_time, 'to_alipay_dict'):
                params['create_time'] = self.create_time.to_alipay_dict()
            else:
                params['create_time'] = self.create_time
        if self.encrypt_type:
            if hasattr(self.encrypt_type, 'to_alipay_dict'):
                params['encrypt_type'] = self.encrypt_type.to_alipay_dict()
            else:
                params['encrypt_type'] = self.encrypt_type
        if self.ext_info:
            if hasattr(self.ext_info, 'to_alipay_dict'):
                params['ext_info'] = self.ext_info.to_alipay_dict()
            else:
                params['ext_info'] = self.ext_info
        if self.industry_id:
            if hasattr(self.industry_id, 'to_alipay_dict'):
                params['industry_id'] = self.industry_id.to_alipay_dict()
            else:
                params['industry_id'] = self.industry_id
        if self.institution_code:
            if hasattr(self.institution_code, 'to_alipay_dict'):
                params['institution_code'] = self.institution_code.to_alipay_dict()
            else:
                params['institution_code'] = self.institution_code
        if self.item_code:
            if hasattr(self.item_code, 'to_alipay_dict'):
                params['item_code'] = self.item_code.to_alipay_dict()
            else:
                params['item_code'] = self.item_code
        if self.main_status:
            if hasattr(self.main_status, 'to_alipay_dict'):
                params['main_status'] = self.main_status.to_alipay_dict()
            else:
                params['main_status'] = self.main_status
        if self.mobile:
            if hasattr(self.mobile, 'to_alipay_dict'):
                params['mobile'] = self.mobile.to_alipay_dict()
            else:
                params['mobile'] = self.mobile
        if self.msg_type:
            if hasattr(self.msg_type, 'to_alipay_dict'):
                params['msg_type'] = self.msg_type.to_alipay_dict()
            else:
                params['msg_type'] = self.msg_type
        if self.open_id:
            if hasattr(self.open_id, 'to_alipay_dict'):
                params['open_id'] = self.open_id.to_alipay_dict()
            else:
                params['open_id'] = self.open_id
        if self.out_order_no:
            if hasattr(self.out_order_no, 'to_alipay_dict'):
                params['out_order_no'] = self.out_order_no.to_alipay_dict()
            else:
                params['out_order_no'] = self.out_order_no
        if self.region_code:
            if hasattr(self.region_code, 'to_alipay_dict'):
                params['region_code'] = self.region_code.to_alipay_dict()
            else:
                params['region_code'] = self.region_code
        if self.source_trace_id:
            if hasattr(self.source_trace_id, 'to_alipay_dict'):
                params['source_trace_id'] = self.source_trace_id.to_alipay_dict()
            else:
                params['source_trace_id'] = self.source_trace_id
        if self.sub_status:
            if hasattr(self.sub_status, 'to_alipay_dict'):
                params['sub_status'] = self.sub_status.to_alipay_dict()
            else:
                params['sub_status'] = self.sub_status
        if self.template_info:
            if hasattr(self.template_info, 'to_alipay_dict'):
                params['template_info'] = self.template_info.to_alipay_dict()
            else:
                params['template_info'] = self.template_info
        if self.update_time:
            if hasattr(self.update_time, 'to_alipay_dict'):
                params['update_time'] = self.update_time.to_alipay_dict()
            else:
                params['update_time'] = self.update_time
        if self.user_id:
            if hasattr(self.user_id, 'to_alipay_dict'):
                params['user_id'] = self.user_id.to_alipay_dict()
            else:
                params['user_id'] = self.user_id
        if self.uuid:
            if hasattr(self.uuid, 'to_alipay_dict'):
                params['uuid'] = self.uuid.to_alipay_dict()
            else:
                params['uuid'] = self.uuid
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = AlipayEcoCityserviceGovcaseProgressSyncModel()
        if 'app_code' in d:
            o.app_code = d['app_code']
        if 'biz_source' in d:
            o.biz_source = d['biz_source']
        if 'cert_name' in d:
            o.cert_name = d['cert_name']
        if 'cert_type' in d:
            o.cert_type = d['cert_type']
        if 'certificate_number' in d:
            o.certificate_number = d['certificate_number']
        if 'create_time' in d:
            o.create_time = d['create_time']
        if 'encrypt_type' in d:
            o.encrypt_type = d['encrypt_type']
        if 'ext_info' in d:
            o.ext_info = d['ext_info']
        if 'industry_id' in d:
            o.industry_id = d['industry_id']
        if 'institution_code' in d:
            o.institution_code = d['institution_code']
        if 'item_code' in d:
            o.item_code = d['item_code']
        if 'main_status' in d:
            o.main_status = d['main_status']
        if 'mobile' in d:
            o.mobile = d['mobile']
        if 'msg_type' in d:
            o.msg_type = d['msg_type']
        if 'open_id' in d:
            o.open_id = d['open_id']
        if 'out_order_no' in d:
            o.out_order_no = d['out_order_no']
        if 'region_code' in d:
            o.region_code = d['region_code']
        if 'source_trace_id' in d:
            o.source_trace_id = d['source_trace_id']
        if 'sub_status' in d:
            o.sub_status = d['sub_status']
        if 'template_info' in d:
            o.template_info = d['template_info']
        if 'update_time' in d:
            o.update_time = d['update_time']
        if 'user_id' in d:
            o.user_id = d['user_id']
        if 'uuid' in d:
            o.uuid = d['uuid']
        return o


