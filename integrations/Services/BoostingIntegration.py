

import os

from injector import inject
from integrations.Utils.APIClient import APIClient
from django.conf import settings
from rest_framework import status

class BoostingIntegration:

    @inject
    def __init__(self, clientService: APIClient):
        self.clientService = clientService

    def auth(self):
        self.clientService.setBaseUrl(settings.AI_SEARCH_BASE_URL)
        data =dict()
        data['username'] = os.getenv('AI_SEARCH_USERNAME')
        data['password'] = os.getenv('AI_SEARCH_PASSWORD')
        response, status_code = self.clientService.post(endpoint='api/token/', data=data)
        return response, status_code
    
    def post(self, data):
        response, status_code = self.auth()
        if status_code != status.HTTP_200_OK:
            return response, status_code
        token = response['access']

        return self.clientService.post(
            endpoint='boosting/api/sync/boosting-rules/', 
            token=token, 
            data=data
            )
    
    def patch(self, data, id):
        response, status_code = self.auth()
        if status_code != status.HTTP_200_OK:
            return response, status_code
        token = response['access']

        return self.clientService.patch(
            endpoint=f"boosting/api/sync/boosting-rules/{id}/", 
            token=token, 
            data=data
            )
        
    def delete(self, id):
        response, status_code = self.auth()
        if status_code != status.HTTP_200_OK:
            return response, status_code
        token = response['access']

        return self.clientService.delete(
            endpoint=f"boosting/api/sync/boosting-rules/{id}/", 
            token=token
            )

