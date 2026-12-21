#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse
from alipay.aop.api.domain.InsPetPicDataRsp import InsPetPicDataRsp


class AlipayInsPetUserprofileQueryResponse(AlipayResponse):

    def __init__(self):
        super(AlipayInsPetUserprofileQueryResponse, self).__init__()
        self._identify_id = None
        self._pet_birthday = None
        self._pet_gender = None
        self._pet_nick = None
        self._pet_no_baby = None
        self._pet_pic_list = None
        self._pet_species = None
        self._pet_species_code = None
        self._pet_type = None

    @property
    def identify_id(self):
        return self._identify_id

    @identify_id.setter
    def identify_id(self, value):
        self._identify_id = value
    @property
    def pet_birthday(self):
        return self._pet_birthday

    @pet_birthday.setter
    def pet_birthday(self, value):
        self._pet_birthday = value
    @property
    def pet_gender(self):
        return self._pet_gender

    @pet_gender.setter
    def pet_gender(self, value):
        self._pet_gender = value
    @property
    def pet_nick(self):
        return self._pet_nick

    @pet_nick.setter
    def pet_nick(self, value):
        self._pet_nick = value
    @property
    def pet_no_baby(self):
        return self._pet_no_baby

    @pet_no_baby.setter
    def pet_no_baby(self, value):
        self._pet_no_baby = value
    @property
    def pet_pic_list(self):
        return self._pet_pic_list

    @pet_pic_list.setter
    def pet_pic_list(self, value):
        if isinstance(value, list):
            self._pet_pic_list = list()
            for i in value:
                if isinstance(i, InsPetPicDataRsp):
                    self._pet_pic_list.append(i)
                else:
                    self._pet_pic_list.append(InsPetPicDataRsp.from_alipay_dict(i))
    @property
    def pet_species(self):
        return self._pet_species

    @pet_species.setter
    def pet_species(self, value):
        self._pet_species = value
    @property
    def pet_species_code(self):
        return self._pet_species_code

    @pet_species_code.setter
    def pet_species_code(self, value):
        self._pet_species_code = value
    @property
    def pet_type(self):
        return self._pet_type

    @pet_type.setter
    def pet_type(self, value):
        self._pet_type = value

    def parse_response_content(self, response_content):
        response = super(AlipayInsPetUserprofileQueryResponse, self).parse_response_content(response_content)
        if 'identify_id' in response:
            self.identify_id = response['identify_id']
        if 'pet_birthday' in response:
            self.pet_birthday = response['pet_birthday']
        if 'pet_gender' in response:
            self.pet_gender = response['pet_gender']
        if 'pet_nick' in response:
            self.pet_nick = response['pet_nick']
        if 'pet_no_baby' in response:
            self.pet_no_baby = response['pet_no_baby']
        if 'pet_pic_list' in response:
            self.pet_pic_list = response['pet_pic_list']
        if 'pet_species' in response:
            self.pet_species = response['pet_species']
        if 'pet_species_code' in response:
            self.pet_species_code = response['pet_species_code']
        if 'pet_type' in response:
            self.pet_type = response['pet_type']
