# Task Management API

A comprehensive Django REST API for task management with JWT authentication, object-level permissions, and advanced filtering capabilities.

## Features

- **JWT Authentication**: Secure user registration and login with access and refresh tokens
- **Task Management**: Create, read, update, and delete tasks with proper permissions
- **Object-Level Permissions**: Users can only access tasks they created or are assigned to
- **Advanced Filtering**: Filter tasks by status, assignee, creator, and search by title/description
- **Pagination**: Built-in pagination for task lists
- **Custom Actions**: Complete tasks, reassign tasks, and update status with permission checks
- **User Management**: User registration and profile management

## Requirements

- Python 3.8+
- Django 4.2+
- Django REST Framework 3.14+
- djangorestframework-simplejwt 5.3+

## Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd task-management-api
   ```

2. **Create and activate virtual environment**
   ```bash
   python -m venv .venv
   # On Windows
   .venv\Scripts\activate
   # On macOS/Linux
   source .venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create superuser (optional)**
   ```bash
   python manage.py createsuperuser
   ```

6. **Run the development server**
   ```bash
   python manage.py runserver
   ```

The API will be available at `http://localhost:8000/api/`

## API Endpoints

### Authentication

- `POST /api/token/` - Login and get JWT tokens
- `POST /api/token/refresh/` - Refresh access token

### Users

- `POST /api/users/register/` - User registration
- `GET /api/users/` - List users (for task assignment)
- `GET /api/users/{id}/` - Get user details

### Tasks

- `GET /api/tasks/` - List tasks (with filtering and pagination)
- `POST /api/tasks/` - Create new task
- `GET /api/tasks/{id}/` - Get task details
- `PUT /api/tasks/{id}/` - Update task (full update)
- `PATCH /api/tasks/{id}/` - Partial task update
- `DELETE /api/tasks/{id}/` - Delete task
- `PATCH /api/tasks/{id}/status/` - Update task status
- `PATCH /api/tasks/{id}/reassign/` - Reassign task to another user
- `PATCH /api/tasks/{id}/complete/` - Mark task as completed

## API Usage Examples

### 1. User Registration

```bash
curl -X POST http://localhost:8000/api/users/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "john_doe",
    "password": "secure_password123",
    "password2": "secure_password123",
    "email": "john@example.com",
    "first_name": "John",
    "last_name": "Doe"
  }'
```

### 2. User Login

```bash
curl -X POST http://localhost:8000/api/token/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "john_doe",
    "password": "secure_password123"
  }'
```

Response:
```json
{
  "access": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
}
```

### 3. Create Task

```bash
curl -X POST http://localhost:8000/api/tasks/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Complete project documentation",
    "description": "Write comprehensive documentation for the new feature",
    "assigned_to_id": 2
  }'
```

### 4. List Tasks with Filtering

```bash
curl -X GET "http://localhost:8000/api/tasks/?status=pending&assigned_to=2&search=documentation" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### 5. Update Task Status

```bash
curl -X PATCH http://localhost:8000/api/tasks/1/status/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "status": "in_progress"
  }'
```

### 6. Reassign Task

```bash
curl -X PATCH http://localhost:8000/api/tasks/1/reassign/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "assigned_to_id": 3
  }'
```

### 7. Complete Task

```bash
curl -X PATCH http://localhost:8000/api/tasks/1/complete/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

## Permission System

### Task Access Control

- **Task Creator**: Full access (read, update, delete, reassign)
- **Task Assignee**: Read access and status update permissions
- **Other Users**: No access

### Custom Actions Permissions

- **Status Updates**: Only assigned users can update task status
- **Task Completion**: Only assigned users can mark tasks as completed
- **Task Reassignment**: Only task creators can reassign tasks

## Filtering and Search

### Available Filters

- `status`: Filter by task status (pending, in_progress, done)
- `assigned_to`: Filter by assignee user ID
- `created_by`: Filter by task creator user ID

### Search Fields

- `title`: Search in task titles
- `description`: Search in task descriptions

### Ordering

- `created_at`: Sort by creation date
- `updated_at`: Sort by last update date
- `title`: Sort alphabetically by title

## Pagination

The API includes built-in pagination with a default page size of 10 items. Pagination metadata is included in list responses:

```json
{
  "count": 25,
  "next": "http://localhost:8000/api/tasks/?page=2",
  "previous": null,
  "results": [...]
}
```

## Database Schema

### User Model (Django Default)
- `id`: Primary key
- `username`: Unique username
- `email`: User email
- `first_name`: First name
- `last_name`: Last name
- `date_joined`: Registration date

### Task Model
- `id`: Primary key
- `title`: Task title (max 200 characters)
- `description`: Task description (optional)
- `status`: Task status (pending, in_progress, done)
- `created_by`: Foreign key to User (task creator)
- `assigned_to`: Foreign key to User (task assignee, optional)
- `created_at`: Creation timestamp
- `updated_at`: Last update timestamp

## Security Features

- JWT-based authentication
- Object-level permissions
- Password validation
- CORS configuration
- Secure token handling

## Development

### Running Tests

```bash
python manage.py test
```

### Code Quality

The project follows Django best practices and includes:
- Proper model relationships
- Custom permissions
- Comprehensive serializers
- RESTful API design
- Proper error handling

## Production Considerations

Before deploying to production:

1. Change `SECRET_KEY` in settings.py
2. Set `DEBUG = False`
3. Configure proper database (PostgreSQL recommended)
4. Set up proper CORS settings
5. Configure static file serving
6. Set up proper logging
7. Use environment variables for sensitive settings

## License

This project is open source and available under the MIT License.
