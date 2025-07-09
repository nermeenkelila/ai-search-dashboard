from enum import Enum

class Device(Enum):
    IOS = 'ios'
    ANDROID = 'android'
    
    @classmethod
    def choices(cls):
        return [(item.value, item.name) for item in cls]