# Eurostar Django Application

This is a Django web application that replicates the functionality of the original tkinter GUI application for managing Eurostar database operations.

## Features

- **View Passengers**: Display all passengers in a table format
- **Query Employee Trips**: Search for trips assigned to a specific employee by employee ID

## Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Database Configuration

Update the database settings in `eurostar_project/settings.py`:

```python
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.mysql",
        "NAME": "eurostar",  # Your database name
        "USER": "your_username",  # Your MySQL username
        "PASSWORD": "your_password",  # Your MySQL password
        "HOST": "localhost",
        "PORT": "3306",
    }
}
```

### 3. Database Setup

Make sure your MySQL database exists and contains the required tables:

- `Passenger`
- `Trip`
- `Route`
- `Crew_Assignment`

Run migrations （optional）if you don‘t need the function of administrator of the system then there is no need to do the following commands

```bash
python manage.py makemigrations（optional）
python manage.py migrate
# if error occurs
python manage.py migrate --fake-initial
```

### 4. Run the Development Server（must）

```bash
python manage.py runserver
```

### 5. Access the Application

Open your web browser and navigate to: `http://127.0.0.1:8000/` step 4 and 5 can also be done by clicking the run_server.bat file

## Usage

1. **View Passengers**: Click the "View Passengers" button to display all passengers in a table
2. **Query Employee Trips**: Enter an employee ID and click "Query Employee Trips" to see all trips assigned to that employee

## Project Structure

```
eurostar_django/
├── eurostar/                    # Django app
│   ├── migrations/             # Database migrations
│   ├── templates/eurostar/     # HTML templates
│   │   └── index.html         # Main application template
│   ├── models.py              # Database models
│   ├── views.py               # View functions
│   ├── urls.py                # App URL patterns
│   └── ...
├── eurostar_project/          # Django project settings
│   ├── settings.py            # Project settings
│   ├── urls.py                # Main URL patterns
│   └── ...
├── manage.py                  # Django management script
├── requirements.txt           # Python dependencies
└── README.md                  # This file
```

## Database Models

The application uses the following models that map to your existing database tables:

- **Passenger**: Stores passenger information
- **Trip**: Stores trip details
- **Route**: Stores route information
- **CrewAssignment**: Links employees to trips

## Notes

- The application uses Django's ORM to interact with the database
- AJAX is used for dynamic data loading without page refresh
- The interface is responsive and works on different screen sizes
- Error handling is implemented for database operations and user input validation

## 6. supervisor creation

> User.objects.create_superuser('the name of supervisor', 'admin@example.com', 'the password you want to use for the system')

After creation log

> http://127.0.0.1:8000/admin/

to create user in other words supervisor has the right to design who can use the application
