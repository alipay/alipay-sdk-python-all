#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse
from alipay.aop.api.domain.InsPetSpeciesData import InsPetSpeciesData


class AlipayInsPetSpeciesIdentifyResponse(AlipayResponse):

    def __init__(self):
        super(AlipayInsPetSpeciesIdentifyResponse, self).__init__()
        self._pet_species_list = None

    @property
    def pet_species_list(self):
        return self._pet_species_list

    @pet_species_list.setter
    def pet_species_list(self, value):
        if isinstance(value, list):
            self._pet_species_list = list()
            for i in value:
                if isinstance(i, InsPetSpeciesData):
                    self._pet_species_list.append(i)
                else:
                    self._pet_species_list.append(InsPetSpeciesData.from_alipay_dict(i))

    def parse_response_content(self, response_content):
        response = super(AlipayInsPetSpeciesIdentifyResponse, self).parse_response_content(response_content)
        if 'pet_species_list' in response:
            self.pet_species_list = response['pet_species_list']
