
from abc import ABC, abstractmethod
from typing import List, TypeVar, Generic

T = TypeVar('T')

class IBoostingRuleRepository():

    @abstractmethod
    def get(self, id: int):
        pass

    @abstractmethod
    def filter(self, **kwargs) -> List[T]:
        pass
