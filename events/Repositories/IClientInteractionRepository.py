from abc import ABC, abstractmethod
from rest_framework.utils import serializer_helpers
from typing import List, TypeVar, Generic

T = TypeVar('T')

class IClientInteractionRepository(ABC, Generic[T]) :

    @abstractmethod
    def all(self) -> List[T]:
        pass
    @abstractmethod
    def updateOrCreate(self, data: serializer_helpers.ReturnDict)  -> T:
        pass

    @abstractmethod
    def getQueryDetails(self, query_id: int) -> T:
        pass

    @abstractmethod
    def countOfClickedQueries(self, query: str):
        pass

    @abstractmethod    
    def countOfEachClickedQueries(self, query_id: int):
        pass