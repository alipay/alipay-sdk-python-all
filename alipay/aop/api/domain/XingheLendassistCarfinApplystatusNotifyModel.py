#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.constant.ParamConstants import *
from alipay.aop.api.domain.Credit import Credit
from alipay.aop.api.domain.CarfinStatusNotifyOther import CarfinStatusNotifyOther
from alipay.aop.api.domain.CarfinLendServiceInfo import CarfinLendServiceInfo
from alipay.aop.api.domain.SupplementCategoryInfo import SupplementCategoryInfo


class XingheLendassistCarfinApplystatusNotifyModel(object):

    def __init__(self):
        self._apply_no = None
        self._company_info_completed = None
        self._credit_amt = None
        self._credit_amt_expire_date = None
        self._credit_list = None
        self._current_status = None
        self._cust_status = None
        self._fin_drawdown_no = None
        self._fin_org = None
        self._fund_rate = None
        self._identity_verified = None
        self._joint_loan_desc = None
        self._joint_loan_flag = None
        self._loan_amt = None
        self._loan_date = None
        self._loan_rate = None
        self._loan_term = None
        self._loan_term_unit = None
        self._merged_approval_flag = None
        self._mortgage_rate = None
        self._org_drawdown_no = None
        self._other = None
        self._out_apply_no = None
        self._refuse_code = None
        self._refuse_msg = None
        self._repay_type = None
        self._service_fee_rate = None
        self._service_info = None
        self._status = None
        self._supplement_category_list = None
        self._supplement_info_flag = None
        self._supplement_reason = None
        self._support_lend_before_mortgage = None
        self._user_tier = None
        self._valuate_price = None

    @property
    def apply_no(self):
        return self._apply_no

    @apply_no.setter
    def apply_no(self, value):
        self._apply_no = value
    @property
    def company_info_completed(self):
        return self._company_info_completed

    @company_info_completed.setter
    def company_info_completed(self, value):
        self._company_info_completed = value
    @property
    def credit_amt(self):
        return self._credit_amt

    @credit_amt.setter
    def credit_amt(self, value):
        self._credit_amt = value
    @property
    def credit_amt_expire_date(self):
        return self._credit_amt_expire_date

    @credit_amt_expire_date.setter
    def credit_amt_expire_date(self, value):
        self._credit_amt_expire_date = value
    @property
    def credit_list(self):
        return self._credit_list

    @credit_list.setter
    def credit_list(self, value):
        if isinstance(value, list):
            self._credit_list = list()
            for i in value:
                if isinstance(i, Credit):
                    self._credit_list.append(i)
                else:
                    self._credit_list.append(Credit.from_alipay_dict(i))
    @property
    def current_status(self):
        return self._current_status

    @current_status.setter
    def current_status(self, value):
        self._current_status = value
    @property
    def cust_status(self):
        return self._cust_status

    @cust_status.setter
    def cust_status(self, value):
        self._cust_status = value
    @property
    def fin_drawdown_no(self):
        return self._fin_drawdown_no

    @fin_drawdown_no.setter
    def fin_drawdown_no(self, value):
        self._fin_drawdown_no = value
    @property
    def fin_org(self):
        return self._fin_org

    @fin_org.setter
    def fin_org(self, value):
        self._fin_org = value
    @property
    def fund_rate(self):
        return self._fund_rate

    @fund_rate.setter
    def fund_rate(self, value):
        self._fund_rate = value
    @property
    def identity_verified(self):
        return self._identity_verified

    @identity_verified.setter
    def identity_verified(self, value):
        self._identity_verified = value
    @property
    def joint_loan_desc(self):
        return self._joint_loan_desc

    @joint_loan_desc.setter
    def joint_loan_desc(self, value):
        self._joint_loan_desc = value
    @property
    def joint_loan_flag(self):
        return self._joint_loan_flag

    @joint_loan_flag.setter
    def joint_loan_flag(self, value):
        self._joint_loan_flag = value
    @property
    def loan_amt(self):
        return self._loan_amt

    @loan_amt.setter
    def loan_amt(self, value):
        self._loan_amt = value
    @property
    def loan_date(self):
        return self._loan_date

    @loan_date.setter
    def loan_date(self, value):
        self._loan_date = value
    @property
    def loan_rate(self):
        return self._loan_rate

    @loan_rate.setter
    def loan_rate(self, value):
        self._loan_rate = value
    @property
    def loan_term(self):
        return self._loan_term

    @loan_term.setter
    def loan_term(self, value):
        self._loan_term = value
    @property
    def loan_term_unit(self):
        return self._loan_term_unit

    @loan_term_unit.setter
    def loan_term_unit(self, value):
        self._loan_term_unit = value
    @property
    def merged_approval_flag(self):
        return self._merged_approval_flag

    @merged_approval_flag.setter
    def merged_approval_flag(self, value):
        self._merged_approval_flag = value
    @property
    def mortgage_rate(self):
        return self._mortgage_rate

    @mortgage_rate.setter
    def mortgage_rate(self, value):
        self._mortgage_rate = value
    @property
    def org_drawdown_no(self):
        return self._org_drawdown_no

    @org_drawdown_no.setter
    def org_drawdown_no(self, value):
        self._org_drawdown_no = value
    @property
    def other(self):
        return self._other

    @other.setter
    def other(self, value):
        if isinstance(value, CarfinStatusNotifyOther):
            self._other = value
        else:
            self._other = CarfinStatusNotifyOther.from_alipay_dict(value)
    @property
    def out_apply_no(self):
        return self._out_apply_no

    @out_apply_no.setter
    def out_apply_no(self, value):
        self._out_apply_no = value
    @property
    def refuse_code(self):
        return self._refuse_code

    @refuse_code.setter
    def refuse_code(self, value):
        self._refuse_code = value
    @property
    def refuse_msg(self):
        return self._refuse_msg

    @refuse_msg.setter
    def refuse_msg(self, value):
        self._refuse_msg = value
    @property
    def repay_type(self):
        return self._repay_type

    @repay_type.setter
    def repay_type(self, value):
        self._repay_type = value
    @property
    def service_fee_rate(self):
        return self._service_fee_rate

    @service_fee_rate.setter
    def service_fee_rate(self, value):
        self._service_fee_rate = value
    @property
    def service_info(self):
        return self._service_info

    @service_info.setter
    def service_info(self, value):
        if isinstance(value, CarfinLendServiceInfo):
            self._service_info = value
        else:
            self._service_info = CarfinLendServiceInfo.from_alipay_dict(value)
    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        self._status = value
    @property
    def supplement_category_list(self):
        return self._supplement_category_list

    @supplement_category_list.setter
    def supplement_category_list(self, value):
        if isinstance(value, list):
            self._supplement_category_list = list()
            for i in value:
                if isinstance(i, SupplementCategoryInfo):
                    self._supplement_category_list.append(i)
                else:
                    self._supplement_category_list.append(SupplementCategoryInfo.from_alipay_dict(i))
    @property
    def supplement_info_flag(self):
        return self._supplement_info_flag

    @supplement_info_flag.setter
    def supplement_info_flag(self, value):
        self._supplement_info_flag = value
    @property
    def supplement_reason(self):
        return self._supplement_reason

    @supplement_reason.setter
    def supplement_reason(self, value):
        self._supplement_reason = value
    @property
    def support_lend_before_mortgage(self):
        return self._support_lend_before_mortgage

    @support_lend_before_mortgage.setter
    def support_lend_before_mortgage(self, value):
        self._support_lend_before_mortgage = value
    @property
    def user_tier(self):
        return self._user_tier

    @user_tier.setter
    def user_tier(self, value):
        self._user_tier = value
    @property
    def valuate_price(self):
        return self._valuate_price

    @valuate_price.setter
    def valuate_price(self, value):
        self._valuate_price = value


    def to_alipay_dict(self):
        params = dict()
        if self.apply_no:
            if hasattr(self.apply_no, 'to_alipay_dict'):
                params['apply_no'] = self.apply_no.to_alipay_dict()
            else:
                params['apply_no'] = self.apply_no
        if self.company_info_completed:
            if hasattr(self.company_info_completed, 'to_alipay_dict'):
                params['company_info_completed'] = self.company_info_completed.to_alipay_dict()
            else:
                params['company_info_completed'] = self.company_info_completed
        if self.credit_amt:
            if hasattr(self.credit_amt, 'to_alipay_dict'):
                params['credit_amt'] = self.credit_amt.to_alipay_dict()
            else:
                params['credit_amt'] = self.credit_amt
        if self.credit_amt_expire_date:
            if hasattr(self.credit_amt_expire_date, 'to_alipay_dict'):
                params['credit_amt_expire_date'] = self.credit_amt_expire_date.to_alipay_dict()
            else:
                params['credit_amt_expire_date'] = self.credit_amt_expire_date
        if self.credit_list:
            if isinstance(self.credit_list, list):
                for i in range(0, len(self.credit_list)):
                    element = self.credit_list[i]
                    if hasattr(element, 'to_alipay_dict'):
                        self.credit_list[i] = element.to_alipay_dict()
            if hasattr(self.credit_list, 'to_alipay_dict'):
                params['credit_list'] = self.credit_list.to_alipay_dict()
            else:
                params['credit_list'] = self.credit_list
        if self.current_status:
            if hasattr(self.current_status, 'to_alipay_dict'):
                params['current_status'] = self.current_status.to_alipay_dict()
            else:
                params['current_status'] = self.current_status
        if self.cust_status:
            if hasattr(self.cust_status, 'to_alipay_dict'):
                params['cust_status'] = self.cust_status.to_alipay_dict()
            else:
                params['cust_status'] = self.cust_status
        if self.fin_drawdown_no:
            if hasattr(self.fin_drawdown_no, 'to_alipay_dict'):
                params['fin_drawdown_no'] = self.fin_drawdown_no.to_alipay_dict()
            else:
                params['fin_drawdown_no'] = self.fin_drawdown_no
        if self.fin_org:
            if hasattr(self.fin_org, 'to_alipay_dict'):
                params['fin_org'] = self.fin_org.to_alipay_dict()
            else:
                params['fin_org'] = self.fin_org
        if self.fund_rate:
            if hasattr(self.fund_rate, 'to_alipay_dict'):
                params['fund_rate'] = self.fund_rate.to_alipay_dict()
            else:
                params['fund_rate'] = self.fund_rate
        if self.identity_verified:
            if hasattr(self.identity_verified, 'to_alipay_dict'):
                params['identity_verified'] = self.identity_verified.to_alipay_dict()
            else:
                params['identity_verified'] = self.identity_verified
        if self.joint_loan_desc:
            if hasattr(self.joint_loan_desc, 'to_alipay_dict'):
                params['joint_loan_desc'] = self.joint_loan_desc.to_alipay_dict()
            else:
                params['joint_loan_desc'] = self.joint_loan_desc
        if self.joint_loan_flag:
            if hasattr(self.joint_loan_flag, 'to_alipay_dict'):
                params['joint_loan_flag'] = self.joint_loan_flag.to_alipay_dict()
            else:
                params['joint_loan_flag'] = self.joint_loan_flag
        if self.loan_amt:
            if hasattr(self.loan_amt, 'to_alipay_dict'):
                params['loan_amt'] = self.loan_amt.to_alipay_dict()
            else:
                params['loan_amt'] = self.loan_amt
        if self.loan_date:
            if hasattr(self.loan_date, 'to_alipay_dict'):
                params['loan_date'] = self.loan_date.to_alipay_dict()
            else:
                params['loan_date'] = self.loan_date
        if self.loan_rate:
            if hasattr(self.loan_rate, 'to_alipay_dict'):
                params['loan_rate'] = self.loan_rate.to_alipay_dict()
            else:
                params['loan_rate'] = self.loan_rate
        if self.loan_term:
            if hasattr(self.loan_term, 'to_alipay_dict'):
                params['loan_term'] = self.loan_term.to_alipay_dict()
            else:
                params['loan_term'] = self.loan_term
        if self.loan_term_unit:
            if hasattr(self.loan_term_unit, 'to_alipay_dict'):
                params['loan_term_unit'] = self.loan_term_unit.to_alipay_dict()
            else:
                params['loan_term_unit'] = self.loan_term_unit
        if self.merged_approval_flag:
            if hasattr(self.merged_approval_flag, 'to_alipay_dict'):
                params['merged_approval_flag'] = self.merged_approval_flag.to_alipay_dict()
            else:
                params['merged_approval_flag'] = self.merged_approval_flag
        if self.mortgage_rate:
            if hasattr(self.mortgage_rate, 'to_alipay_dict'):
                params['mortgage_rate'] = self.mortgage_rate.to_alipay_dict()
            else:
                params['mortgage_rate'] = self.mortgage_rate
        if self.org_drawdown_no:
            if hasattr(self.org_drawdown_no, 'to_alipay_dict'):
                params['org_drawdown_no'] = self.org_drawdown_no.to_alipay_dict()
            else:
                params['org_drawdown_no'] = self.org_drawdown_no
        if self.other:
            if hasattr(self.other, 'to_alipay_dict'):
                params['other'] = self.other.to_alipay_dict()
            else:
                params['other'] = self.other
        if self.out_apply_no:
            if hasattr(self.out_apply_no, 'to_alipay_dict'):
                params['out_apply_no'] = self.out_apply_no.to_alipay_dict()
            else:
                params['out_apply_no'] = self.out_apply_no
        if self.refuse_code:
            if hasattr(self.refuse_code, 'to_alipay_dict'):
                params['refuse_code'] = self.refuse_code.to_alipay_dict()
            else:
                params['refuse_code'] = self.refuse_code
        if self.refuse_msg:
            if hasattr(self.refuse_msg, 'to_alipay_dict'):
                params['refuse_msg'] = self.refuse_msg.to_alipay_dict()
            else:
                params['refuse_msg'] = self.refuse_msg
        if self.repay_type:
            if hasattr(self.repay_type, 'to_alipay_dict'):
                params['repay_type'] = self.repay_type.to_alipay_dict()
            else:
                params['repay_type'] = self.repay_type
        if self.service_fee_rate:
            if hasattr(self.service_fee_rate, 'to_alipay_dict'):
                params['service_fee_rate'] = self.service_fee_rate.to_alipay_dict()
            else:
                params['service_fee_rate'] = self.service_fee_rate
        if self.service_info:
            if hasattr(self.service_info, 'to_alipay_dict'):
                params['service_info'] = self.service_info.to_alipay_dict()
            else:
                params['service_info'] = self.service_info
        if self.status:
            if hasattr(self.status, 'to_alipay_dict'):
                params['status'] = self.status.to_alipay_dict()
            else:
                params['status'] = self.status
        if self.supplement_category_list:
            if isinstance(self.supplement_category_list, list):
                for i in range(0, len(self.supplement_category_list)):
                    element = self.supplement_category_list[i]
                    if hasattr(element, 'to_alipay_dict'):
                        self.supplement_category_list[i] = element.to_alipay_dict()
            if hasattr(self.supplement_category_list, 'to_alipay_dict'):
                params['supplement_category_list'] = self.supplement_category_list.to_alipay_dict()
            else:
                params['supplement_category_list'] = self.supplement_category_list
        if self.supplement_info_flag:
            if hasattr(self.supplement_info_flag, 'to_alipay_dict'):
                params['supplement_info_flag'] = self.supplement_info_flag.to_alipay_dict()
            else:
                params['supplement_info_flag'] = self.supplement_info_flag
        if self.supplement_reason:
            if hasattr(self.supplement_reason, 'to_alipay_dict'):
                params['supplement_reason'] = self.supplement_reason.to_alipay_dict()
            else:
                params['supplement_reason'] = self.supplement_reason
        if self.support_lend_before_mortgage:
            if hasattr(self.support_lend_before_mortgage, 'to_alipay_dict'):
                params['support_lend_before_mortgage'] = self.support_lend_before_mortgage.to_alipay_dict()
            else:
                params['support_lend_before_mortgage'] = self.support_lend_before_mortgage
        if self.user_tier:
            if hasattr(self.user_tier, 'to_alipay_dict'):
                params['user_tier'] = self.user_tier.to_alipay_dict()
            else:
                params['user_tier'] = self.user_tier
        if self.valuate_price:
            if hasattr(self.valuate_price, 'to_alipay_dict'):
                params['valuate_price'] = self.valuate_price.to_alipay_dict()
            else:
                params['valuate_price'] = self.valuate_price
        return params

    @staticmethod
    def from_alipay_dict(d):
        if not d:
            return None
        o = XingheLendassistCarfinApplystatusNotifyModel()
        if 'apply_no' in d:
            o.apply_no = d['apply_no']
        if 'company_info_completed' in d:
            o.company_info_completed = d['company_info_completed']
        if 'credit_amt' in d:
            o.credit_amt = d['credit_amt']
        if 'credit_amt_expire_date' in d:
            o.credit_amt_expire_date = d['credit_amt_expire_date']
        if 'credit_list' in d:
            o.credit_list = d['credit_list']
        if 'current_status' in d:
            o.current_status = d['current_status']
        if 'cust_status' in d:
            o.cust_status = d['cust_status']
        if 'fin_drawdown_no' in d:
            o.fin_drawdown_no = d['fin_drawdown_no']
        if 'fin_org' in d:
            o.fin_org = d['fin_org']
        if 'fund_rate' in d:
            o.fund_rate = d['fund_rate']
        if 'identity_verified' in d:
            o.identity_verified = d['identity_verified']
        if 'joint_loan_desc' in d:
            o.joint_loan_desc = d['joint_loan_desc']
        if 'joint_loan_flag' in d:
            o.joint_loan_flag = d['joint_loan_flag']
        if 'loan_amt' in d:
            o.loan_amt = d['loan_amt']
        if 'loan_date' in d:
            o.loan_date = d['loan_date']
        if 'loan_rate' in d:
            o.loan_rate = d['loan_rate']
        if 'loan_term' in d:
            o.loan_term = d['loan_term']
        if 'loan_term_unit' in d:
            o.loan_term_unit = d['loan_term_unit']
        if 'merged_approval_flag' in d:
            o.merged_approval_flag = d['merged_approval_flag']
        if 'mortgage_rate' in d:
            o.mortgage_rate = d['mortgage_rate']
        if 'org_drawdown_no' in d:
            o.org_drawdown_no = d['org_drawdown_no']
        if 'other' in d:
            o.other = d['other']
        if 'out_apply_no' in d:
            o.out_apply_no = d['out_apply_no']
        if 'refuse_code' in d:
            o.refuse_code = d['refuse_code']
        if 'refuse_msg' in d:
            o.refuse_msg = d['refuse_msg']
        if 'repay_type' in d:
            o.repay_type = d['repay_type']
        if 'service_fee_rate' in d:
            o.service_fee_rate = d['service_fee_rate']
        if 'service_info' in d:
            o.service_info = d['service_info']
        if 'status' in d:
            o.status = d['status']
        if 'supplement_category_list' in d:
            o.supplement_category_list = d['supplement_category_list']
        if 'supplement_info_flag' in d:
            o.supplement_info_flag = d['supplement_info_flag']
        if 'supplement_reason' in d:
            o.supplement_reason = d['supplement_reason']
        if 'support_lend_before_mortgage' in d:
            o.support_lend_before_mortgage = d['support_lend_before_mortgage']
        if 'user_tier' in d:
            o.user_tier = d['user_tier']
        if 'valuate_price' in d:
            o.valuate_price = d['valuate_price']
        return o


