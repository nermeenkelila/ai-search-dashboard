from enum import Enum

class Operation(Enum):
    CONTAINS = 'contains'
    IS = 'is'
    
    @classmethod
    def choices(cls):
        return [(item.value, item.name) for item in cls]