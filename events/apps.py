from django.apps import AppConfig
from injector import Binder
# from .modules import AppModule

class EventsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'events'

    # def ready(self):
    #     Binder.install(AppModule())
