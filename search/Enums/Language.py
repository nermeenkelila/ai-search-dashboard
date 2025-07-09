from enum import Enum

class Language(Enum):
    ARABIC = 'ar'
    ENGLISH = 'en'
    
    @classmethod
    def choices(cls):
        return [(item.value, item.name) for item in cls]