# Job Application Tracker API

A RESTful API built with Django and Django REST Framework
to help users manage job applications, interviews, and notifications.

## Features

- User registration and JWT authentication
- Job application CRUD operations
- Application status tracking
- Interview scheduling and management
- Dashboard statistics
- Notification management
- Automated interview reminders
- User-specific data access and permissions
- API documentation using Swagger

## Technology Stack

### Backend
- Python
- Django
- Django REST Framework

### Database
- PostgreSQL

### Authentication
- JWT (JSON Web Token)
- Django REST Framework Simple JWT

### API Documentation
- DRF Spectacular
- Swagger UI

### Deployment
- Render
- Gunicorn

### Development Tools
- Visual Studio Code
- Postman
- Git and GitHub


## Installation and Setup

### 1. Clone the repository


 ```bash
 git clone https://github.com/tushar-431/job-application-tracker-api.git
cd job-application-tracker-api
```
### 2. Create a virtual environment
- python -m venv venv

### 3. Activate it on Windows:
- venv\Scripts\activate

### 4. Install dependencies
- pip install -r requirements.txt


### 5. Configure environment variables
- Create a .env file in the project root.

Use .env.example as a reference and configure:
- SECRET_KEY
- DEBUG
- ALLOWED_HOSTS
- DB_NAME
- DB_USER
- DB_PASSWORD
- DB_HOST
- DB_PORT
Make sure PostgreSQL is installed and the database exists.

### 6. Apply migrations
python manage.py migrate

### 7. Create an admin account
python manage.py createsuperuser

### 8. Run the development server
python manage.py runserver

# The API will be available at: http://127.0.0.1:8000/

 **Important:** Never put your actual `.env` values, database password, or secret key in GitHub.



## API Endpoints

All protected endpoints require JWT authentication.

### Authentication

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/token/` | Obtain access and refresh tokens |
| POST | `/api/token/refresh/` | Refresh access token |

### Job Applications

| Method | Endpoint | Description |
|---|---|---|
| GET, POST | `/api/jobs/` | List and create applications |
| GET, PUT, PATCH, DELETE | `/api/jobs/{id}/` | Retrieve, update, and delete applications |

### Dashboard

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/dashboard/` | Application statistics |
| GET | `/api/dashboard/combined/` | Combined dashboard statistics |

### Interviews

| Method | Endpoint | Description |
|---|---|---|
| GET, POST | `/api/interviews/` | List and schedule interviews |
| GET, PUT, PATCH, DELETE | `/api/interviews/{id}/` | Retrieve, update, and delete interviews |
| GET | `/api/interviews/stats/` | Interview statistics |

### Notifications

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/notifications/` | List notifications |
| GET, PATCH, DELETE | `/api/notifications/{id}/` | Retrieve, update, and delete notifications |
| GET | `/api/notifications/unread-count/` | Unread notification count |

### API Documentation

| Resource | URL |
|---|---|
| Swagger UI | `/api/docs/` |
| OpenAPI Schema | `/api/schema/` |
| Django Admin | `/admin/` |


## JWT Authentication

This API uses JSON Web Token (JWT) authentication to secure protected endpoints.

### 1. Obtain JWT Tokens

Send a POST request to:

`/api/token/`

Request body:

```json
{
    "username": "your_username",
    "password": "your_password"
}
```

The response contains:

- Access token
- Refresh token

### 2. Authorize API Requests

Include the access token in the Authorization header:

```http
Authorization: Bearer your_access_token
```

### 3. Refresh Access Token

Send a POST request to:

`/api/token/refresh/`

Request body:

```json
{
    "refresh": "your_refresh_token"
}
```

The API returns a new access token.

### 4. User Permissions

- Users can access only their own job applications.
- Users can manage their own interviews.
- Notifications are associated with individual users.
- Protected endpoints require valid authentication.



## Live Deployment

The API is deployed on Render.

- **Live API:** https://job-application-tracker-api-hfdh.onrender.com/
- **Swagger Documentation:** https://job-application-tracker-api-hfdh.onrender.com/api/docs/

## Project Highlights

- Developed a RESTful API using Django REST Framework.
- Implemented JWT-based authentication.
- Designed user-specific data access and permissions.
- Built dashboard statistics using Django ORM aggregation.
- Implemented interview scheduling and filtering.
- Created automated notification functionality.
- Developed a management command for interview reminders.
- Integrated PostgreSQL as the production database.
- Generated API documentation using Swagger.
- Deployed the application using Render and Gunicorn.

## Author

**Tushar Rajput**

GitHub: https://github.com/tushar-431

