from abc import ABC, abstractmethod
from rest_framework.utils import serializer_helpers
from typing import TypeVar, List

T = TypeVar('T')

class IConfigRepository() :

    @abstractmethod
    def filter(self, **kwargs) -> List[T]:
        pass

    @abstractmethod
    def updateOrCreate(self, data: serializer_helpers.ReturnDict)  -> T:
        pass

    @abstractmethod
    def getFirstRow(self, is_default: bool)  -> T:
        pass

    @abstractmethod
    def updateOrCreateChild(self, config, rule_order):
        pass