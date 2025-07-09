from enum import Enum

class Platform(Enum):
    APP = 'app'
    DESKTOP = 'desktop'
    RESPONSIVE = 'responsive'
    
    @classmethod
    def choices(cls):
        return [(item.value, item.name) for item in cls]