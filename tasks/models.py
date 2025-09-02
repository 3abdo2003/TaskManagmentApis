from django.db import models
from django.contrib.auth.models import User
from guardian.shortcuts import assign_perm


class Task(models.Model):
    """Task model for task management"""
    
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('in_progress', 'In Progress'),
        ('done', 'Done'),
    ]
    
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='created_tasks')
    assigned_to = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='assigned_tasks')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title
    
    def save(self, *args, **kwargs):
        is_new = self.pk is None
        super().save(*args, **kwargs)
        
        if is_new:
            # Assign permissions to creator
            assign_perm('view_task', self.created_by, self)
            assign_perm('change_task', self.created_by, self)
            assign_perm('delete_task', self.created_by, self)
            
            # Assign permissions to assigned user if exists
            if self.assigned_to:
                assign_perm('view_task', self.assigned_to, self)
                assign_perm('change_task', self.assigned_to, self)
    
    def assign_to_user(self, user):
        """Assign task to a user and grant appropriate permissions"""
        # Remove permissions from previous assignee
        if self.assigned_to:
            from guardian.shortcuts import remove_perm
            remove_perm('view_task', self.assigned_to, self)
            remove_perm('change_task', self.assigned_to, self)
        
        # Assign to new user
        self.assigned_to = user
        
        # Grant permissions to new assignee
        assign_perm('view_task', user, self)
        assign_perm('change_task', user, self)
        
        # Save without triggering the save method again
        super().save(update_fields=['assigned_to'])
