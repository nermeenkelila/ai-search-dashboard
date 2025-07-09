from rest_framework.permissions import BasePermission
from rest_framework import permissions

class IsSuperAdmin(BasePermission):
 
    def has_permission(self, request, view):
        return bool(
            request.user and 
            (request.user.groups.filter(name='SUPER_ADMIN').exists() or request.user.is_superuser)
            )
    
class IsSearchAnalyst(BasePermission):
 
    def has_permission(self, request, view):
        return bool(request.user and request.user.groups.filter(name='SEARCH_ANALYST').exists())
    
class IsSearchManager(BasePermission):
 
    def has_permission(self, request, view):
        return bool(request.user and request.user.groups.filter(name='SEARCH_MANAGER').exists())
    
class IsOwner(BasePermission):
    def has_object_permission(self, request, view, obj):
        return bool(request.user and obj == request.user)
    

class IsDjangoAdmin(BasePermission):
 
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_superuser)
