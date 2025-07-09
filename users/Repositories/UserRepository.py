
from app.Repositories.BaseRepository import BaseRepository
from app.Repositories.SqlAdapterRepository import SqlAdapterRepository
from django.contrib.auth.models import User
from injector import inject
from users.models import CustomUser
from .IUserRepository import IUserRepository

class UserRepository(BaseRepository, IUserRepository):

    @inject
    def __init__(self): 
        super().__init__(SqlAdapterRepository(CustomUser))

    def getByEmail(self, email: str):
        return CustomUser.objects.get(email=email)
