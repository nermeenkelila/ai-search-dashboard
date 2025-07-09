
from abc import ABC, abstractmethod
from typing import List, TypeVar

T = TypeVar('T')



class IQueryLogsRepository(ABC) :

    @abstractmethod
    def all(self) -> List[T]:
        pass

    @abstractmethod
    def getTotalSearchesCount(self, data: dict):
        pass

    @abstractmethod    
    def getZeroResultQueries(self, data: dict):
        pass

    @abstractmethod
    def getTopSearches(self, data: dict, limit: int):
        pass

    @abstractmethod    
    def getSearchVolumePerDate(self, data: dict):
        pass

    @abstractmethod
    def getTotalSearches(self, data: dict, limit: int):
        pass

    @abstractmethod
    def getUniqueSearches(self, data: dict, limit: int):
        pass

    @abstractmethod    
    def getSearchVolumePerHour(self, data: dict):
        pass

    @abstractmethod    
    def getSearchVolumePerMonth(self, data: dict):
        pass