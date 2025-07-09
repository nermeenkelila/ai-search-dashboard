
from app.Repositories.BaseRepository import BaseRepository
from app.Repositories.SqlAdapterRepository import SqlAdapterRepository
from categories.models import Category
from injector import inject
from .ICategoryRepository import ICategoryRepository

class CategoryRepository(BaseRepository, ICategoryRepository):

    @inject
    def __init__(self): 
        super().__init__(SqlAdapterRepository(Category))
