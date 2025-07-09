from enum import Enum

class BoostingCriteria(Enum):
    PRODUCT = 'product'
    BRAND = 'brand'
    CATEGORY = 'category'
    
    @classmethod
    def choices(cls):
        return [(item.value, item.name) for item in cls]