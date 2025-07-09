from enum import Enum

class Status(Enum):
    ACTIVE = 'active'
    PAUSED = 'paused'
    ENDED = 'ended'
    
    @classmethod
    def choices(cls):
        return [(item.value, item.name) for item in cls]