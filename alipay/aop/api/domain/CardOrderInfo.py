#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *
from alipay.aop.api.domain.AxfCardBindInfo import AxfCardBindInfo
from alipay.aop.api.domain.AxfOrderMemoInfo import AxfOrderMemoInfo
from alipay.aop.api.domain.DamagesConsultInfo import DamagesConsultInfo
from alipay.aop.api.domain.DamagesInfo import DamagesInfo
from alipay.aop.api.domain.DeductionPlanInfo import DeductionPlanInfo
from alipay.aop.api.domain.CardExpandOrderInfo import CardExpandOrderInfo


class CardOrderInfo(object):

    def __init__(self):
        self._aftersales_id = None
        self._aftersales_status = None
        self._available_amount = None
        self._axf_card_bind_info = None
        self._axf_order_memo_info = None
        self._cancel_type = None
        self._cancelled_cash = None
        self._card_id = None
        self._card_status = None
        self._card_template_id = None
        self._card_type = None
        self._create_date = None
        self._damages_consult = None
        self._damages_info = None
        self._deduction_plan_list = None
        self._discount_cash = None
        self._discount_plan_cash = None
        self._discount_refund_cash = None
        self._funding_model = None
        self._gmt_active = None
        self._gmt_expired = None
        self._latest_expand_order_info = None
        self._merchant_pid = None
        self._name = None
        self._open_id = None
        self._order_amount = None
        self._order_id = None
        self._order_scene = None
        self._order_type = None
        self._origin_price_total = None
        self._out_order_no = None
        self._penalty_amount = None
        self._refund_amount = None
        self._refund_cash = None
        self._refund_time = None
        self._remain_amount = None
        self._remain_count = None
        self._sale_price_total = None
        self._sell_rel_shop_id = None
        self._shop_id = None
        self._signed_order_agreement = None
        self._sub_account_id = None
        self._total_count = None
        self._trade_no = None
        self._usable_cash = None
        self._used_amount = None
        self._used_cash = None
        self._used_count = None
        self._user_id = None
        self._user_name = None
        self._user_phone = None
        self._zft_smid_list = None

    @property
    def aftersales_id(self):
        return self._aftersales_id

    @aftersales_id.setter
    def aftersales_id(self, value):
        self._aftersales_id = value
    @property
    def aftersales_status(self):
        return self._aftersales_status

    @aftersales_status.setter
    def aftersales_status(self, value):
        self._aftersales_status = value
    @property
    def available_amount(self):
        return self._available_amount

    @available_amount.setter
    def available_amount(self, value):
        self._available_amount = value
    @property
    def axf_card_bind_info(self):
        return self._axf_card_bind_info

    @axf_card_bind_info.setter
    def axf_card_bind_info(self, value):
        if isinstance(value, AxfCardBindInfo):
            self._axf_card_bind_info = value
        else:
            self._axf_card_bind_info = AxfCardBindInfo.from_alipay_dict(value)
    @property
    def axf_order_memo_info(self):
        return self._axf_order_memo_info

    @axf_order_memo_info.setter
    def axf_order_memo_info(self, value):
        if isinstance(value, AxfOrderMemoInfo):
            self._axf_order_memo_info = value
        else:
            self._axf_order_memo_info = AxfOrderMemoInfo.from_alipay_dict(value)
    @property
    def cancel_type(self):
        return self._cancel_type

    @cancel_type.setter
    def cancel_type(self, value):
        self._cancel_type = value
    @property
    def cancelled_cash(self):
        return self._cancelled_cash

    @cancelled_cash.setter
    def cancelled_cash(self, value):
        self._cancelled_cash = value
    @property
    def card_id(self):
        return self._card_id

    @card_id.setter
    def card_id(self, value):
        self._card_id = value
    @property
    def card_status(self):
        return self._card_status

    @card_status.setter
    def card_status(self, value):
        self._card_status = value
    @property
    def card_template_id(self):
        return self._card_template_id

    @card_template_id.setter
    def card_template_id(self, value):
        self._card_template_id = value
    @property
    def card_type(self):
        return self._card_type

    @card_type.setter
    def card_type(self, value):
        self._card_type = value
    @property
    def create_date(self):
        return self._create_date

    @create_date.setter
    def create_date(self, value):
        self._create_date = value
    @property
    def damages_consult(self):
        return self._damages_consult

    @damages_consult.setter
    def damages_consult(self, value):
        if isinstance(value, DamagesConsultInfo):
            self._damages_consult = value
        else:
            self._damages_consult = DamagesConsultInfo.from_alipay_dict(value)
    @property
    def damages_info(self):
        return self._damages_info

    @damages_info.setter
    def damages_info(self, value):
        if isinstance(value, DamagesInfo):
            self._damages_info = value
        else:
            self._damages_info = DamagesInfo.from_alipay_dict(value)
    @property
    def deduction_plan_list(self):
        return self._deduction_plan_list

    @deduction_plan_list.setter
    def deduction_plan_list(self, value):
        if isinstance(value, list):
            self._deduction_plan_list = list()
            for i in value:
                if isinstance(i, DeductionPlanInfo):
                    self._deduction_plan_list.append(i)
                else:
                    self._deduction_plan_list.append(DeductionPlanInfo.from_alipay_dict(i))
    @property
    def discount_cash(self):
        return self._discount_cash

    @discount_cash.setter
    def discount_cash(self, value):
        self._discount_cash = value
    @property
    def discount_plan_cash(self):
        return self._discount_plan_cash

    @discount_plan_cash.setter
    def discount_plan_cash(self, value):
        self._discount_plan_cash = value
    @property
    def discount_refund_cash(self):
        return self._discount_refund_cash

    @discount_refund_cash.setter
    def discount_refund_cash(self, value):
        self._discount_refund_cash = value
    @property
    def funding_model(self):
        return self._funding_model

    @funding_model.setter
    def funding_model(self, value):
        self._funding_model = value
    @property
    def gmt_active(self):
        return self._gmt_active

    @gmt_active.setter
    def gmt_active(self, value):
        self._gmt_active = value
    @property
    def gmt_expired(self):
        return self._gmt_expired

    @gmt_expired.setter
    def gmt_expired(self, value):
        self._gmt_expired = value
    @property
    def latest_expand_order_info(self):
        return self._latest_expand_order_info

    @latest_expand_order_info.setter
    def latest_expand_order_info(self, value):
        if isinstance(value, CardExpandOrderInfo):
            self._latest_expand_order_info = value
        else:
            self._latest_expand_order_info = CardExpandOrderInfo.from_alipay_dict(value)
    @property
    def merchant_pid(self):
        return self._merchant_pid

    @merchant_pid.setter
    def merchant_pid(self, value):
        self._merchant_pid = value
    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = value
    @property
    def open_id(self):
        return self._open_id

    @open_id.setter
    def open_id(self, value):
        self._open_id = value
    @property
    def order_amount(self):
        return self._order_amount

    @order_amount.setter
    def order_amount(self, value):
        self._order_amount = value
    @property
    def order_id(self):
        return self._order_id

    @order_id.setter
    def order_id(self, value):
        self._order_id = value
    @property
    def order_scene(self):
        return self._order_scene

    @order_scene.setter
    def order_scene(self, value):
        self._order_scene = value
    @property
    def order_type(self):
        return self._order_type

    @order_type.setter
    def order_type(self, value):
        self._order_type = value
    @property
    def origin_price_total(self):
        return self._origin_price_total

    @origin_price_total.setter
    def origin_price_total(self, value):
        self._origin_price_total = value
    @property
    def out_order_no(self):
        return self._out_order_no

    @out_order_no.setter
    def out_order_no(self, value):
        self._out_order_no = value
    @property
    def penalty_amount(self):
        return self._penalty_amount

    @penalty_amount.setter
    def penalty_amount(self, value):
        self._penalty_amount = value
    @property
    def refund_amount(self):
        return self._refund_amount

    @refund_amount.setter
    def refund_amount(self, value):
        self._refund_amount = value
    @property
    def refund_cash(self):
        return self._refund_cash

    @refund_cash.setter
    def refund_cash(self, value):
        self._refund_cash = value
    @property
    def refund_time(self):
        return self._refund_time

    @refund_time.setter
    def refund_time(self, value):
        self._refund_time = value
    @property
    def remain_amount(self):
        return self._remain_amount

    @remain_amount.setter
    def remain_amount(self, value):
        self._remain_amount = value
    @property
    def remain_count(self):
        return self._remain_count

    @remain_count.setter
    def remain_count(self, value):
        self._remain_count = value
    @property
    def sale_price_total(self):
        return self._sale_price_total

    @sale_price_total.setter
    def sale_price_total(self, value):
        self._sale_price_total = value
    @property
    def sell_rel_shop_id(self):
        return self._sell_rel_shop_id

    @sell_rel_shop_id.setter
    def sell_rel_shop_id(self, value):
        self._sell_rel_shop_id = value
    @property
    def shop_id(self):
        return self._shop_id

    @shop_id.setter
    def shop_id(self, value):
        self._shop_id = value
    @property
    def signed_order_agreement(self):
        return self._signed_order_agreement

    @signed_order_agreement.setter
    def signed_order_agreement(self, value):
        self._signed_order_agreement = value
    @property
    def sub_account_id(self):
        return self._sub_account_id

    @sub_account_id.setter
    def sub_account_id(self, value):
        self._sub_account_id = value
    @property
    def total_count(self):
        return self._total_count

    @total_count.setter
    def total_count(self, value):
        self._total_count = value
    @property
    def trade_no(self):
        return self._trade_no

    @trade_no.setter
    def trade_no(self, value):
        self._trade_no = value
    @property
    def usable_cash(self):
        return self._usable_cash

    @usable_cash.setter
    def usable_cash(self, value):
        self._usable_cash = value
    @property
    def used_amount(self):
        return self._used_amount

    @used_amount.setter
    def used_amount(self, value):
        self._used_amount = value
    @property
    def used_cash(self):
        return self._used_cash

    @used_cash.setter
    def used_cash(self, value):
        self._used_cash = value
    @property
    def used_count(self):
        return self._used_count

    @used_count.setter
    def used_count(self, value):
        self._used_count = value
    @property
    def user_id(self):
        return self._user_id

    @user_id.setter
    def user_id(self, value):
        self._user_id = value
    @property
    def user_name(self):
        return self._user_name

    @user_name.setter
    def user_name(self, value):
        self._user_name = value
    @property
    def user_phone(self):
        return self._user_phone

    @user_phone.setter
    def user_phone(self, value):
        self._user_phone = value
    @property
    def zft_smid_list(self):
        return self._zft_smid_list

    @zft_smid_list.setter
    def zft_smid_list(self, value):
        if isinstance(value, list):
            self._zft_smid_list = list()
            for i in value:
                self._zft_smid_list.append(i)


    def to_alipay_dict(self):
        params = dict()
        if self.aftersales_id:
            if hasattr(self.aftersales_id, 'to_alipay_dict'):
                params['aftersales_id'] = self.aftersales_id.to_alipay_dict()
            else:
                params['aftersales_id'] = self.aftersales_id
        if self.aftersales_status:
            if hasattr(self.aftersales_status, 'to_alipay_dict'):
                params['aftersales_status'] = self.aftersales_status.to_alipay_dict()
            else:
                params['aftersales_status'] = self.aftersales_status
        if self.available_amount:
            if hasattr(self.available_amount, 'to_alipay_dict'):
                params['available_amount'] = self.available_amount.to_alipay_dict()
            else:
                params['available_amount'] = self.available_amount
        if self.axf_card_bind_info:
            if hasattr(self.axf_card_bind_info, 'to_alipay_dict'):
                params['axf_card_bind_info'] = self.axf_card_bind_info.to_alipay_dict()
            else:
                params['axf_card_bind_info'] = self.axf_card_bind_info
        if self.axf_order_memo_info:
            if hasattr(self.axf_order_memo_info, 'to_alipay_dict'):
                params['axf_order_memo_info'] = self.axf_order_memo_info.to_alipay_dict()
            else:
                params['axf_order_memo_info'] = self.axf_order_memo_info
        if self.cancel_type:
            if hasattr(self.cancel_type, 'to_alipay_dict'):
                params['cancel_type'] = self.cancel_type.to_alipay_dict()
            else:
                params['cancel_type'] = self.cancel_type
        if self.cancelled_cash:
            if hasattr(self.cancelled_cash, 'to_alipay_dict'):
                params['cancelled_cash'] = self.cancelled_cash.to_alipay_dict()
            else:
                params['cancelled_cash'] = self.cancelled_cash
        if self.card_id:
            if hasattr(self.card_id, 'to_alipay_dict'):
                params['card_id'] = self.card_id.to_alipay_dict()
            else:
                params['card_id'] = self.card_id
        if self.card_status:
            if hasattr(self.card_status, 'to_alipay_dict'):
                params['card_status'] = self.card_status.to_alipay_dict()
            else:
                params['card_status'] = self.card_status
        if self.card_template_id:
            if hasattr(self.card_template_id, 'to_alipay_dict'):
                params['card_template_id'] = self.card_template_id.to_alipay_dict()
            else:
                params['card_template_id'] = self.card_template_id
        if self.card_type:
            if hasattr(self.card_type, 'to_alipay_dict'):
                params['card_type'] = self.card_type.to_alipay_dict()
            else:
                params['card_type'] = self.card_type
        if self.create_date:
            if hasattr(self.create_date, 'to_alipay_dict'):
                params['create_date'] = self.create_date.to_alipay_dict()
            else:
                params['create_date'] = self.create_date
        if self.damages_consult:
            if hasattr(self.damages_consult, 'to_alipay_dict'):
                params['damages_consult'] = self.damages_consult.to_alipay_dict()
            else:
                params['damages_consult'] = self.damages_consult
        if self.damages_info:
            if hasattr(self.damages_info, 'to_alipay_dict'):
                params['damages_info'] = self.damages_info.to_alipay_dict()
            else:
                params['damages_info'] = self.damages_info
        if self.deduction_plan_list:
            if isinstance(self.deduction_plan_list, list):
                for i in range(0, len(self.deduction_plan_list)):
                    element = self.deduction_plan_list[i]
                    if hasattr(element, 'to_alipay_dict'):
                        self.deduction_plan_list[i] = element.to_alipay_dict()
            if hasattr(self.deduction_plan_list, 'to_alipay_dict'):
                params['deduction_plan_list'] = self.deduction_plan_list.to_alipay_dict()
            else:
                params['deduction_plan_list'] = self.deduction_plan_list
        if self.discount_cash:
            if hasattr(self.discount_cash, 'to_alipay_dict'):
                params['discount_cash'] = self.discount_cash.to_alipay_dict()
            else:
                params['discount_cash'] = self.discount_cash
        if self.discount_plan_cash:
            if hasattr(self.discount_plan_cash, 'to_alipay_dict'):
                params['discount_plan_cash'] = self.discount_plan_cash.to_alipay_dict()
            else:
                params['discount_plan_cash'] = self.discount_plan_cash
        if self.discount_refund_cash:
            if hasattr(self.discount_refund_cash, 'to_alipay_dict'):
                params['discount_refund_cash'] = self.discount_refund_cash.to_alipay_dict()
            else:
                params['discount_refund_cash'] = self.discount_refund_cash
        if self.funding_model:
            if hasattr(self.funding_model, 'to_alipay_dict'):
                params['funding_model'] = self.funding_model.to_alipay_dict()
            else:
                params['funding_model'] = self.funding_model
        if self.gmt_active:
            if hasattr(self.gmt_active, 'to_alipay_dict'):
                params['gmt_active'] = self.gmt_active.to_alipay_dict()
            else:
                params['gmt_active'] = self.gmt_active
        if self.gmt_expired:
            if hasattr(self.gmt_expired, 'to_alipay_dict'):
                params['gmt_expired'] = self.gmt_expired.to_alipay_dict()
            else:
                params['gmt_expired'] = self.gmt_expired
        if self.latest_expand_order_info:
            if hasattr(self.latest_expand_order_info, 'to_alipay_dict'):
                params['latest_expand_order_info'] = self.latest_expand_order_info.to_alipay_dict()
            else:
                params['latest_expand_order_info'] = self.latest_expand_order_info
        if self.merchant_pid:
            if hasattr(self.merchant_pid, 'to_alipay_dict'):
                params['merchant_pid'] = self.merchant_pid.to_alipay_dict()
            else:
                params['merchant_pid'] = self.merchant_pid
        if self.name:
            if hasattr(self.name, 'to_alipay_dict'):
                params['name'] = self.name.to_alipay_dict()
            else:
                params['name'] = self.name
        if self.open_id:
            if hasattr(self.open_id, 'to_alipay_dict'):
                params['open_id'] = self.open_id.to_alipay_dict()
            else:
                params['open_id'] = self.open_id
        if self.order_amount:
            if hasattr(self.order_amount, 'to_alipay_dict'):
                params['order_amount'] = self.order_amount.to_alipay_dict()
            else:
                params['order_amount'] = self.order_amount
        if self.order_id:
            if hasattr(self.order_id, 'to_alipay_dict'):
                params['order_id'] = self.order_id.to_alipay_dict()
            else:
                params['order_id'] = self.order_id
        if self.order_scene:
            if hasattr(self.order_scene, 'to_alipay_dict'):
                params['order_scene'] = self.order_scene.to_alipay_dict()
            else:
                params['order_scene'] = self.order_scene
        if self.order_type:
            if hasattr(self.order_type, 'to_alipay_dict'):
                params['order_type'] = self.order_type.to_alipay_dict()
            else:
                params['order_type'] = self.order_type
        if self.origin_price_total:
            if hasattr(self.origin_price_total, 'to_alipay_dict'):
                params['origin_price_total'] = self.origin_price_total.to_alipay_dict()
            else:
                params['origin_price_total'] = self.origin_price_total
        if self.out_order_no:
            if hasattr(self.out_order_no, 'to_alipay_dict'):
                params['out_order_no'] = self.out_order_no.to_alipay_dict()
            else:
                params['out_order_no'] = self.out_order_no
        if self.penalty_amount:
            if hasattr(self.penalty_amount, 'to_alipay_dict'):
                params['penalty_amount'] = self.penalty_amount.to_alipay_dict()
            else:
                params['penalty_amount'] = self.penalty_amount
        if self.refund_amount:
            if hasattr(self.refund_amount, 'to_alipay_dict'):
                params['refund_amount'] = self.refund_amount.to_alipay_dict()
            else:
                params['refund_amount'] = self.refund_amount
        if self.refund_cash:
            if hasattr(self.refund_cash, 'to_alipay_dict'):
                params['refund_cash'] = self.refund_cash.to_alipay_dict()
            else:
                params['refund_cash'] = self.refund_cash
        if self.refund_time:
            if hasattr(self.refund_time, 'to_alipay_dict'):
                params['refund_time'] = self.refund_time.to_alipay_dict()
            else:
                params['refund_time'] = self.refund_time
        if self.remain_amount:
            if hasattr(self.remain_amount, 'to_alipay_dict'):
                params['remain_amount'] = self.remain_amount.to_alipay_dict()
            else:
                params['remain_amount'] = self.remain_amount
        if self.remain_count:
            if hasattr(self.remain_count, 'to_alipay_dict'):
                params['remain_count'] = self.remain_count.to_alipay_dict()
            else:
                params['remain_count'] = self.remain_count
        if self.sale_price_total:
            if hasattr(self.sale_price_total, 'to_alipay_dict'):
                params['sale_price_total'] = self.sale_price_total.to_alipay_dict()
            else:
                params['sale_price_total'] = self.sale_price_total
        if self.sell_rel_shop_id:
            if hasattr(self.sell_rel_shop_id, 'to_alipay_dict'):
                params['sell_rel_shop_id'] = self.sell_rel_shop_id.to_alipay_dict()
            else:
                params['sell_rel_shop_id'] = self.sell_rel_shop_id
        if self.shop_id:
            if hasattr(self.shop_id, 'to_alipay_dict'):
                params['shop_id'] = self.shop_id.to_alipay_dict()
            else:
                params['shop_id'] = self.shop_id
        if self.signed_order_agreement:
            if hasattr(self.signed_order_agreement, 'to_alipay_dict'):
                params['signed_order_agreement'] = self.signed_order_agreement.to_alipay_dict()
            else:
                params['signed_order_agreement'] = self.signed_order_agreement
        if self.sub_account_id:
            if hasattr(self.sub_account_id, 'to_alipay_dict'):
                params['sub_account_id'] = self.sub_account_id.to_alipay_dict()
            else:
                params['sub_account_id'] = self.sub_account_id
        if self.total_count:
            if hasattr(self.total_count, 'to_alipay_dict'):
                params['total_count'] = self.total_count.to_alipay_dict()
            else:
                params['total_count'] = self.total_count
        if self.trade_no:
            if hasattr(self.trade_no, 'to_alipay_dict'):
                params['trade_no'] = self.trade_no.to_alipay_dict()
            else:
                params['trade_no'] = self.trade_no
        if self.usable_cash:
            if hasattr(self.usable_cash, 'to_alipay_dict'):
                params['usable_cash'] = self.usable_cash.to_alipay_dict()
            else:
                params['usable_cash'] = self.usable_cash
        if self.used_amount:
            if hasattr(self.used_amount, 'to_alipay_dict'):
                params['used_amount'] = self.used_amount.to_alipay_dict()
            else:
                params['used_amount'] = self.used_amount
        if self.used_cash:
            if hasattr(self.used_cash, 'to_alipay_dict'):
                params['used_cash'] = self.used_cash.to_alipay_dict()
            else:
                params['used_cash'] = self.used_cash
        if self.used_count:
            if hasattr(self.used_count, 'to_alipay_dict'):
                params['used_count'] = self.used_count.to_alipay_dict()
            else:
                params['used_count'] = self.used_count
        if self.user_id:
            if hasattr(self.user_id, 'to_alipay_dict'):
                params['user_id'] = self.user_id.to_alipay_dict()
            else:
                params['user_id'] = self.user_id
        if self.user_name:
            if hasattr(self.user_name, 'to_alipay_dict'):
                params['user_name'] = self.user_name.to_alipay_dict()
            else:
                params['user_name'] = self.user_name
        if self.user_phone:
            if hasattr(self.user_phone, 'to_alipay_dict'):
                params['user_phone'] = self.user_phone.to_alipay_dict()
            else:
                params['user_phone'] = self.user_phone
        if self.zft_smid_list:
            if isinstance(self.zft_smid_list, list):
                for i in range(0, len(self.zft_smid_list)):
                    element = self.zft_smid_list[i]
                    if hasattr(element, 'to_alipay_dict'):
                        self.zft_smid_list[i] = element.to_alipay_dict()
            if hasattr(self.zft_smid_list, 'to_alipay_dict'):
                params['zft_smid_list'] = self.zft_smid_list.to_alipay_dict()
            else:
                params['zft_smid_list'] = self.zft_smid_list
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = CardOrderInfo()
        if 'aftersales_id' in d:
            o.aftersales_id = d['aftersales_id']
        if 'aftersales_status' in d:
            o.aftersales_status = d['aftersales_status']
        if 'available_amount' in d:
            o.available_amount = d['available_amount']
        if 'axf_card_bind_info' in d:
            o.axf_card_bind_info = d['axf_card_bind_info']
        if 'axf_order_memo_info' in d:
            o.axf_order_memo_info = d['axf_order_memo_info']
        if 'cancel_type' in d:
            o.cancel_type = d['cancel_type']
        if 'cancelled_cash' in d:
            o.cancelled_cash = d['cancelled_cash']
        if 'card_id' in d:
            o.card_id = d['card_id']
        if 'card_status' in d:
            o.card_status = d['card_status']
        if 'card_template_id' in d:
            o.card_template_id = d['card_template_id']
        if 'card_type' in d:
            o.card_type = d['card_type']
        if 'create_date' in d:
            o.create_date = d['create_date']
        if 'damages_consult' in d:
            o.damages_consult = d['damages_consult']
        if 'damages_info' in d:
            o.damages_info = d['damages_info']
        if 'deduction_plan_list' in d:
            o.deduction_plan_list = d['deduction_plan_list']
        if 'discount_cash' in d:
            o.discount_cash = d['discount_cash']
        if 'discount_plan_cash' in d:
            o.discount_plan_cash = d['discount_plan_cash']
        if 'discount_refund_cash' in d:
            o.discount_refund_cash = d['discount_refund_cash']
        if 'funding_model' in d:
            o.funding_model = d['funding_model']
        if 'gmt_active' in d:
            o.gmt_active = d['gmt_active']
        if 'gmt_expired' in d:
            o.gmt_expired = d['gmt_expired']
        if 'latest_expand_order_info' in d:
            o.latest_expand_order_info = d['latest_expand_order_info']
        if 'merchant_pid' in d:
            o.merchant_pid = d['merchant_pid']
        if 'name' in d:
            o.name = d['name']
        if 'open_id' in d:
            o.open_id = d['open_id']
        if 'order_amount' in d:
            o.order_amount = d['order_amount']
        if 'order_id' in d:
            o.order_id = d['order_id']
        if 'order_scene' in d:
            o.order_scene = d['order_scene']
        if 'order_type' in d:
            o.order_type = d['order_type']
        if 'origin_price_total' in d:
            o.origin_price_total = d['origin_price_total']
        if 'out_order_no' in d:
            o.out_order_no = d['out_order_no']
        if 'penalty_amount' in d:
            o.penalty_amount = d['penalty_amount']
        if 'refund_amount' in d:
            o.refund_amount = d['refund_amount']
        if 'refund_cash' in d:
            o.refund_cash = d['refund_cash']
        if 'refund_time' in d:
            o.refund_time = d['refund_time']
        if 'remain_amount' in d:
            o.remain_amount = d['remain_amount']
        if 'remain_count' in d:
            o.remain_count = d['remain_count']
        if 'sale_price_total' in d:
            o.sale_price_total = d['sale_price_total']
        if 'sell_rel_shop_id' in d:
            o.sell_rel_shop_id = d['sell_rel_shop_id']
        if 'shop_id' in d:
            o.shop_id = d['shop_id']
        if 'signed_order_agreement' in d:
            o.signed_order_agreement = d['signed_order_agreement']
        if 'sub_account_id' in d:
            o.sub_account_id = d['sub_account_id']
        if 'total_count' in d:
            o.total_count = d['total_count']
        if 'trade_no' in d:
            o.trade_no = d['trade_no']
        if 'usable_cash' in d:
            o.usable_cash = d['usable_cash']
        if 'used_amount' in d:
            o.used_amount = d['used_amount']
        if 'used_cash' in d:
            o.used_cash = d['used_cash']
        if 'used_count' in d:
            o.used_count = d['used_count']
        if 'user_id' in d:
            o.user_id = d['user_id']
        if 'user_name' in d:
            o.user_name = d['user_name']
        if 'user_phone' in d:
            o.user_phone = d['user_phone']
        if 'zft_smid_list' in d:
            o.zft_smid_list = d['zft_smid_list']
        return o


