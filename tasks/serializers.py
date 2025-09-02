from rest_framework import serializers
from .models import Task
from users.serializers import UserSerializer


class TaskSerializer(serializers.ModelSerializer):
    """Serializer for Task model"""
    created_by = UserSerializer(read_only=True)
    assigned_to = UserSerializer(read_only=True)
    assigned_to_id = serializers.IntegerField(write_only=True, required=False, allow_null=True)
    
    class Meta:
        model = Task
        fields = ('id', 'title', 'description', 'status', 'created_by', 'assigned_to', 
                 'assigned_to_id', 'created_at', 'updated_at')
        read_only_fields = ('id', 'created_by', 'created_at', 'updated_at')
    
    def create(self, validated_data):
        validated_data['created_by'] = self.context['request'].user
        return super().create(validated_data)


class TaskAssignSerializer(serializers.ModelSerializer):
    """Serializer for assigning tasks to users"""
    assigned_to_id = serializers.IntegerField(required=True)
    
    class Meta:
        model = Task
        fields = ('assigned_to_id',)
