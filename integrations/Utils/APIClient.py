
from requests.exceptions import HTTPError
import requests
from rest_framework_simplejwt.tokens import AccessToken
from rest_framework import status

class APIClient:

    def __init__(self):
        self.base_url = None
        self.session = requests.Session()

    
    def setBaseUrl(self, base_url: str):
        self.base_url = base_url 
           
    def _getHeaders(self, token=None, extra_headers=None):
        headers = {
            'Content-Type': 'application/json',
            'Accept': 'application/json',
        }
        
        if token:
            if isinstance(token, str):
                headers['Authorization'] = f'Bearer {token}'
            else:
                headers['Authorization'] = f'Bearer {AccessToken.for_user(token.user)}'
        
        if extra_headers:
            headers.update(extra_headers)
            
        return headers
    
    def get(self, endpoint, token=None, params=None, extra_headers=None):
        url = f"{self.base_url}{endpoint}"
        headers = self._getHeaders(token, extra_headers)
        
        try:
            response = self.session.get(
                url,
                headers=headers,
                params=params,
                timeout=10
            )
            return self._handleResponse(response)
        except requests.exceptions.RequestException as e:
            if e.response is not None:
                return  e.response.json().get('detail', str(e)), e.response.status_code
            return  getattr(e, 'args', [{}])[0] if e.args else {}, status.HTTP_400_BAD_REQUEST
            
    def post(self, endpoint, token=None, data=None, extra_headers=None):

        url = f"{self.base_url}{endpoint}"
        headers = self._getHeaders(token, extra_headers)
        
        try:
            response = self.session.post(
                url,
                headers=headers,
                json=data,
                timeout=10
            )
            return self._handleResponse(response)
        except requests.exceptions.RequestException as e:
            if e.response is not None:
                return  e.response.json().get('detail', str(e)), e.response.status_code
            return  getattr(e, 'args', [{}])[0] if e.args else {}, status.HTTP_400_BAD_REQUEST
        
    def _handleResponse(self, response):
        try:
            response.raise_for_status()
            return response.json() if response.content else None, response.status_code
        except HTTPError as http_err:
            error_data = {
                'status_code': response.status_code,
                'error': str(http_err),
                'details': response.json() if response.content else None
            }
            return error_data, response.status_code
        
    def patch(self, endpoint, token=None, data=None, extra_headers=None):

        url = f"{self.base_url}{endpoint}"
        headers = self._getHeaders(token, extra_headers)
        print(f"{data}")
        print(url)
        try:
            response = self.session.patch(
                url,
                headers=headers,
                json=data,
                timeout=10
            )
            return self._handleResponse(response)
        except requests.exceptions.RequestException as e:
            return  getattr(e, 'args', [{}])[0] if e.args else {}, status.HTTP_400_BAD_REQUEST
            
        
    def delete(self, endpoint, token=None, data=None, extra_headers=None):
        
        url = f"{self.base_url}{endpoint}"
        headers = self._getHeaders(token, extra_headers)
        
        try:
            response = self.session.delete(
                url,
                headers=headers,
                json=data,
                timeout=10
            )
            # DELETE often returns 204 No Content
            if response.status_code == 204:
                return {'status': 'success', 'message': 'Resource deleted'}, response.status_code
            response.raise_for_status()
            return response.json(), response.status_code
        except requests.exceptions.RequestException as e:
            return  getattr(e, 'args', [{}])[0] if e.args else {}, status.HTTP_400_BAD_REQUEST
            