from rest_framework import permissions
from guardian.shortcuts import get_objects_for_user


class TaskPermission(permissions.BasePermission):
    """
    Custom permission for tasks using django-guardian:
    - Users can only access tasks they have explicit permissions for
    """
    
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated
    
    def has_object_permission(self, request, view, obj):
        # Check if user has view permission for this specific task
        return request.user.has_perm('view_task', obj)


class TaskCreatePermission(permissions.BasePermission):
    """Permission for creating tasks"""
    
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated


class TaskListPermission(permissions.BasePermission):
    """Permission for listing tasks - users can only see tasks they have access to"""
    
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated
