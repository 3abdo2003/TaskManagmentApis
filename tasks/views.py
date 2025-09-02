from rest_framework import generics, permissions, status, filters
from rest_framework.response import Response
from rest_framework.decorators import action
from django_filters.rest_framework import DjangoFilterBackend
from django.contrib.auth.models import User
from guardian.shortcuts import get_objects_for_user
from .models import Task
from .serializers import (
    TaskSerializer, 
    TaskAssignSerializer
)
from .permissions import TaskPermission, TaskCreatePermission, TaskListPermission


class TaskListCreateView(generics.ListCreateAPIView):
    """View for listing and creating tasks"""
    serializer_class = TaskSerializer
    permission_classes = [TaskListPermission]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['status', 'assigned_to', 'created_by']
    search_fields = ['title', 'description']
    ordering_fields = ['created_at', 'updated_at', 'title']
    ordering = ['-created_at']
    
    def get_queryset(self):
        """Filter tasks based on user permissions using django-guardian"""
        user = self.request.user
        # Users can only see tasks they have explicit permissions for
        return get_objects_for_user(user, 'tasks.view_task')


class TaskDetailView(generics.RetrieveUpdateDestroyAPIView):
    """View for retrieving, updating, and deleting individual tasks"""
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    permission_classes = [TaskPermission]


class TaskCompleteView(generics.UpdateAPIView):
    """View for completing tasks - only assigned users can complete"""
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated]  # Temporarily bypass django-guardian
    http_method_names = ['post']
    
    def post(self, request, *args, **kwargs):
        task = self.get_object()
        
        # Check if user is assigned to this task
        assigned_user_id = task.assigned_to.id if task.assigned_to else None
        current_user_id = request.user.id
        
        # Check if user is assigned to this task
        if assigned_user_id != current_user_id:
            return Response(
                {"detail": "Only assigned users can mark tasks as completed."},
                status=status.HTTP_403_FORBIDDEN
            )
        
        # Mark task as done
        task.status = 'done'
        task.save()
        
        return Response(
            {"detail": "Task marked as completed.", "status": "done"},
            status=status.HTTP_200_OK
        )


class TaskAssignView(generics.UpdateAPIView):
    """View for assigning tasks to users - only creators can assign"""
    queryset = Task.objects.all()
    serializer_class = TaskAssignSerializer
    permission_classes = [TaskPermission]
    http_method_names = ['post']
    
    def post(self, request, *args, **kwargs):
        task = self.get_object()
        
        # Check if user is the creator of this task
        if task.created_by.id != request.user.id:
            return Response(
                {"detail": "Only task creators can assign tasks."},
                status=status.HTTP_403_FORBIDDEN
            )
        
        assigned_to_id = request.data.get('assigned_to_id')
        if not assigned_to_id:
            return Response(
                {"detail": "assigned_to_id is required."},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            assigned_user = User.objects.get(id=assigned_to_id)
            # Use the model method to assign task and handle permissions
            task.assign_to_user(assigned_user)
            
            return Response(
                {"detail": f"Task assigned to {assigned_user.username}"},
                status=status.HTTP_200_OK
            )
        except User.DoesNotExist:
            return Response(
                {"detail": "User not found."},
                status=status.HTTP_404_NOT_FOUND
            )
