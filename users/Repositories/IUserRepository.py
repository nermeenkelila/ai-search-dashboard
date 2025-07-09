
from abc import ABC, abstractmethod
from typing import List, TypeVar, Generic

T = TypeVar('T')

class IUserRepository():

    @abstractmethod
    def get(self, id: int):
        pass

    @abstractmethod
    def all(self) -> List[T]:
        pass

    @abstractmethod
    def filter(self, **kwargs) -> List[T]:
        pass

    @abstractmethod
    def getByEmail(self, email: str):
        pass
