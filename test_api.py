#!/usr/bin/env python3
"""
Test script for the Task Management API
"""
import requests
import json
import time

BASE_URL = "http://localhost:8000/api"

def test_user_registration():
    """Test user registration"""
    print("Testing user registration...")
    
    # Use timestamp to make username unique
    timestamp = int(time.time())
    username = f"testuser{timestamp}"
    
    data = {
        "username": username,
        "password": "testpass123",
        "password2": "testpass123",
        "email": f"test{timestamp}@example.com",
        "first_name": "Test",
        "last_name": "User"
    }
    
    response = requests.post(f"{BASE_URL}/register/", json=data)
    print(f"Registration response: {response.status_code}")
    if response.status_code == 201:
        user_data = response.json()
        print("User registered successfully!")
        print(f"User ID: {user_data.get('id')}")
        return user_data
    else:
        print(f"Registration failed: {response.text}")
        return None

def test_user_login():
    """Test user login"""
    print("\nTesting user login...")
    
    data = {
        "username": "testuser",
        "password": "testpass123"
    }
    
    response = requests.post(f"{BASE_URL}/token/", json=data)
    print(f"Login response: {response.status_code}")
    if response.status_code == 200:
        tokens = response.json()
        print("Login successful!")
        return tokens['access']
    else:
        print(f"Login failed: {response.text}")
        return None

def test_create_task(access_token):
    """Test task creation"""
    print("\nTesting task creation...")
    
    headers = {"Authorization": f"Bearer {access_token}"}
    data = {
        "title": "Test Task",
        "description": "This is a test task",
        "assigned_to_id": None  # Will be assigned to creator by default
    }
    
    response = requests.post(f"{BASE_URL}/tasks/", json=data, headers=headers)
    print(f"Task creation response: {response.status_code}")
    if response.status_code == 201:
        task = response.json()
        print("Task created successfully!")
        return task['id']
    else:
        print(f"Task creation failed: {response.text}")
        return None

def test_assign_task_to_self(access_token, task_id, user_id):
    """Test assigning task to self"""
    print(f"\nTesting assign task {task_id} to self (user {user_id})...")
    
    headers = {"Authorization": f"Bearer {access_token}"}
    data = {
        "assigned_to_id": user_id
    }
    
    response = requests.post(f"{BASE_URL}/tasks/{task_id}/assign/", json=data, headers=headers)
    print(f"Assign task response: {response.status_code}")
    if response.status_code == 200:
        result = response.json()
        print("Task assigned successfully!")
        return result
    else:
        print(f"Assign task failed: {response.text}")
        return None

def test_list_tasks(access_token):
    """Test task listing"""
    print("\nTesting task listing...")
    
    headers = {"Authorization": f"Bearer {access_token}"}
    response = requests.get(f"{BASE_URL}/tasks/", headers=headers)
    print(f"Task listing response: {response.status_code}")
    if response.status_code == 200:
        tasks = response.json()
        print(f"Found {tasks['count']} tasks")
        return tasks
    else:
        print(f"Task listing failed: {response.text}")
        return None

def test_get_task(access_token, task_id):
    """Test getting a specific task"""
    print(f"\nTesting get task {task_id}...")
    
    headers = {"Authorization": f"Bearer {access_token}"}
    response = requests.get(f"{BASE_URL}/tasks/{task_id}/", headers=headers)
    print(f"Get task response: {response.status_code}")
    if response.status_code == 200:
        task = response.json()
        print(f"Task retrieved: {task['title']}")
        return task
    else:
        print(f"Get task failed: {response.text}")
        return None

def test_complete_task(access_token, task_id):
    """Test completing a task"""
    print(f"\nTesting complete task {task_id}...")
    
    headers = {"Authorization": f"Bearer {access_token}"}
    response = requests.post(f"{BASE_URL}/tasks/{task_id}/complete/", headers=headers)
    print(f"Complete task response: {response.status_code}")
    if response.status_code == 200:
        result = response.json()
        print("Task completed successfully!")
        return result
    else:
        print(f"Complete task failed: {response.text}")
        return None

def main():
    """Main test function"""
    print("Starting Task Management API tests...")
    
    # Test user registration
    user_data = test_user_registration()
    if not user_data:
        print("Cannot continue without user registration")
        return
    
    user_id = user_data.get('id')
    
    # Test user login
    access_token = test_user_login()
    if not access_token:
        print("Cannot continue without login")
        return
    
    # Test task creation
    task_id = test_create_task(access_token)
    if not task_id:
        print("Cannot continue without task creation")
        return
    
    # Test task listing
    test_list_tasks(access_token)
    
    # Test getting specific task
    test_get_task(access_token, task_id)
    
    # Test assigning task to self
    test_assign_task_to_self(access_token, task_id, user_id)
    
    # Check task details after assignment
    print(f"\nChecking task details after assignment...")
    task_details = test_get_task(access_token, task_id)
    if task_details:
        print(f"Task assigned_to: {task_details.get('assigned_to')}")
        print(f"Task assigned_to_id: {task_details.get('assigned_to', {}).get('id') if task_details.get('assigned_to') else None}")
    
    # Test completing task
    test_complete_task(access_token, task_id)
    
    print("\nAll tests completed!")

if __name__ == "__main__":
    main()
