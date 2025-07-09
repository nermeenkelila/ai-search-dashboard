

import os

from injector import inject
from brands.Repositories.IBrandRepository import IBrandRepository
from integrations.Utils.APIClient import APIClient
from django.conf import settings
from rest_framework import status
from brands.serializers import BrandSerializer

class BrandsIntegration:

    @inject
    def __init__(self, clientService: APIClient, repository: IBrandRepository):
        self.clientService = clientService
        self.repository = repository

    def auth(self):
        self.clientService.setBaseUrl(settings.AI_SEARCH_BASE_URL)
        data =dict()
        data['username'] = os.getenv('AI_SEARCH_USERNAME')
        data['password'] = os.getenv('AI_SEARCH_PASSWORD')
        response, status_code = self.clientService.post(endpoint='api/token/', data=data)
        return response, status_code
    
    def sync(self):
        response, status_code = self.auth()
        if status_code != status.HTTP_200_OK:
            return response, status_code
        token = response['access']

        params = dict()
        params['page'] = 1
        params['page_size'] = 10
        response, status_code =  self.clientService.get(
            endpoint='catalog/sync/brands/', 
            token=token, 
            params=params
            )
        if status_code != status.HTTP_200_OK:
            return response, status_code
        self.addBrandsRecord(response.get('data'))
        while response.get('current_page') != response.get('total_pages'):
            params['page'] += 1
            response, status_code =  self.clientService.get(
            endpoint='catalog/sync/brands/', 
            token=token, 
            params=params
            )
            if status_code != status.HTTP_200_OK:
                break
            self.addBrandsRecord(response.get('data'))
        return response, status.HTTP_200_OK

    def addBrandsRecord(self, data):
        for item in data:
            serializer = BrandSerializer(data=item)
            if serializer.is_valid():
                self.repository.getOrCreate(serializer.validated_data)


