# Employee Management System

A simple Employee Management System built with Python Flask that provides CRUD operations for managing employee records.

## Features

- **CRUD Operations**: Create, Read, Update, and Delete employee records
- **REST API**: Complete REST API endpoints for all operations
- **Web Interface**: User-friendly HTML templates for managing employees
- **Database**: SQLite database for data persistence
- **Validation**: Input validation and error handling
- **Responsive Design**: Bootstrap-based responsive UI

## Employee Model

Each employee has the following fields:
- `id`: Unique identifier (auto-generated)
- `name`: Employee name (required, 2-100 characters)
- `email`: Employee email (required, unique, valid email format)
- `role`: Employee role (required, predefined options)
- `salary`: Employee salary (required, positive number)

## Available Roles

- Developer
- Manager
- Designer
- Analyst
- Tester
- HR
- Admin

## Installation

1. **Clone/Download the project**
2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```
3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

1. **Start the Flask application**:
   ```bash
   python app.py
   ```

2. **Open your web browser** and navigate to:
   ```
   http://localhost:5000
   ```

The application will automatically create the SQLite database (`employees.db`) on first run.

## Web Interface

### Pages Available:
- **Home** (`/`): List all employees with edit/delete actions
- **Add Employee** (`/add`): Form to add new employees
- **Edit Employee** (`/edit/<id>`): Form to edit existing employees

### Features:
- Responsive design with Bootstrap
- Form validation with error messages
- Success/error flash messages
- Confirmation dialogs for delete actions
- API testing interface

## REST API Endpoints

### Base URL: `http://localhost:5000/api`

### 1. Get All Employees
```http
GET /api/employees
```
**Response:**
```json
{
    "success": true,
    "employees": [
        {
            "id": 1,
            "name": "John Doe",
            "email": "john.doe@example.com",
            "role": "Developer",
            "salary": 75000.0
        }
    ]
}
```

### 2. Get Specific Employee
```http
GET /api/employees/{id}
```
**Response:**
```json
{
    "success": true,
    "employee": {
        "id": 1,
        "name": "John Doe",
        "email": "john.doe@example.com",
        "role": "Developer",
        "salary": 75000.0
    }
}
```

### 3. Create New Employee
```http
POST /api/employees
Content-Type: application/json

{
    "name": "Jane Smith",
    "email": "jane.smith@example.com",
    "role": "Manager",
    "salary": 85000
}
```
**Response:**
```json
{
    "success": true,
    "employee": {
        "id": 2,
        "name": "Jane Smith",
        "email": "jane.smith@example.com",
        "role": "Manager",
        "salary": 85000.0
    }
}
```

### 4. Update Employee
```http
PUT /api/employees/{id}
Content-Type: application/json

{
    "name": "Jane Smith Updated",
    "salary": 90000
}
```
**Response:**
```json
{
    "success": true,
    "employee": {
        "id": 2,
        "name": "Jane Smith Updated",
        "email": "jane.smith@example.com",
        "role": "Manager",
        "salary": 90000.0
    }
}
```

### 5. Delete Employee
```http
DELETE /api/employees/{id}
```
**Response:**
```json
{
    "success": true,
    "message": "Employee deleted successfully"
}
```

## Error Responses

All API endpoints return error responses in the following format:
```json
{
    "success": false,
    "error": "Error description"
}
```

Common HTTP status codes:
- `400`: Bad Request (validation errors)
- `404`: Not Found (employee doesn't exist)
- `500`: Internal Server Error

## Input Validation

### Web Forms:
- **Name**: Required, 2-100 characters
- **Email**: Required, valid email format, unique
- **Role**: Required, must be from predefined list
- **Salary**: Required, positive number

### API Validation:
- All required fields must be present
- Email format validation
- Email uniqueness check
- Salary must be a positive number
- Role must be valid (optional validation)

## Testing the API

### Using curl:

1. **Get all employees:**
   ```bash
   curl http://localhost:5000/api/employees
   ```

2. **Create an employee:**
   ```bash
   curl -X POST http://localhost:5000/api/employees \
        -H "Content-Type: application/json" \
        -d '{"name":"Test User","email":"test@example.com","role":"Developer","salary":70000}'
   ```

3. **Update an employee:**
   ```bash
   curl -X PUT http://localhost:5000/api/employees/1 \
        -H "Content-Type: application/json" \
        -d '{"salary":80000}'
   ```

4. **Delete an employee:**
   ```bash
   curl -X DELETE http://localhost:5000/api/employees/1
   ```

### Using the Web Interface:
- Each page includes an API testing section
- You can test API endpoints directly from the web interface
- Results are displayed in real-time

## File Structure

```
employee-management-system/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── employees.db          # SQLite database (created automatically)
└── templates/            # HTML templates
    ├── base.html         # Base template with navigation
    ├── index.html        # Employee list page
    ├── add_employee.html # Add employee form
    └── edit_employee.html # Edit employee form
```

## Development Notes

- The application runs in debug mode by default
- Database is automatically created on first run
- All templates extend from `base.html` for consistent styling
- Bootstrap 5 is used for responsive design
- Font Awesome icons for better UI
- CSRF protection enabled for forms
- Session-based flash messaging for user feedback

## Production Deployment

For production deployment:

1. **Set environment variables:**
   ```bash
   export FLASK_ENV=production
   export SECRET_KEY="your-secure-secret-key"
   ```

2. **Use a production WSGI server:**
   ```bash
   pip install gunicorn
   gunicorn app:app
   ```

3. **Consider using PostgreSQL instead of SQLite:**
   ```python
   app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://user:pass@localhost/db'
   ```

## License

This project is open source and available under the MIT License.
