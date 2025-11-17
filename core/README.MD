# RecipeBook

A Django-based web application for managing and sharing recipes. Users can create, read, update, and delete recipes with images, as well as manage user authentication.

## Project Structure

```
MyTest/
├── core/                 # Main Django project
│   ├── settings.py      # Django settings
│   ├── urls.py          # URL routing
│   └── manage.py        # Django management script
├── vege/                # Recipe app (Main app)
│   ├── models.py        # Recipe, Department, Student, StudentID models
│   ├── views.py         # Recipe views (login, logout, register, CRUD)
│   ├── seed.py          # Database seeding script for students
│   └── templates/
├── home/                # Secondary app
│   ├── models.py        # Person and Car models
│   └── views.py
├── public/              # Media files (uploaded recipe images)
├── db.sqlite3           # SQLite database
└── env/                 # Virtual environment
```

## Features

- **User Authentication**: Register, login, and logout functionality
- **Recipe Management**: Create, read, update, and delete recipes
- **Image Upload**: Upload recipe images
- **Search Functionality**: Search recipes by name
- **User-Specific Recipes**: Associate recipes with authenticated users
- **Student Management**: Manage student records with departments
- **Database Seeding**: Automated student data generation using Faker

## Models

### Recipe Model (`vege/models.py`)
- `user` - ForeignKey to User (optional)
- `receipe_name` - CharField (max 100)
- `receipe_description` - TextField
- `receipe_image` - ImageField

### Department Model (`vege/models.py`)
- `department` - CharField (max 100)

### StudentID Model (`vege/models.py`)
- `student_id` - CharField (max 100)

### Student Model (`vege/models.py`)
- `department` - ForeignKey to Department
- `student_id` - OneToOneField to StudentID
- `student_name` - CharField (max 100)
- `student_email` - EmailField (unique)
- `student_age` - IntegerField (default 18)
- `student_address` - TextField

### Person Model (`home/models.py`)
- `name` - CharField (max 100)
- `age` - IntegerField
- `email` - EmailField
- `phone` - CharField (max 15)

### Car Model (`home/models.py`)
- `car_name` - CharField (max 100)
- `Speed` - IntegerField (default 50)

## Installation

### Prerequisites
- Python 3.8+
- Django 5.2
- pip (Python package manager)

### Setup Instructions

1. **Navigate to the project:**
   ```bash
   cd C:\Users\msi-pc\Desktop\MyTest
   ```

2. **Activate virtual environment:**
   ```bash
   env\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install django faker pillow
   ```

4. **Run migrations:**
   ```bash
   python manage.py migrate
   ```

5. **Create a superuser (admin):**
   ```bash
   python manage.py createsuperuser
   ```

6. **Start the development server:**
   ```bash
   python manage.py runserver
   ```

7. **Access the application:**
   - Website: `http://127.0.0.1:8000/`
   - Admin: `http://127.0.0.1:8000/admin/`

## Usage

### User Authentication
- **Register**: Navigate to `/register_page/` and create a new account
- **Login**: Navigate to `/login/` and enter credentials
- **Logout**: Click logout to end session

### Recipe Management
- **View Recipes**: Navigate to `/receipes/` (requires login)
- **Create Recipe**: Submit form with recipe name, description, and image
- **Update Recipe**: Click update button and modify recipe details
- **Delete Recipe**: Click delete button to remove a recipe

### Seed Database with Students
Run the seeding script to populate student data:
```bash
python manage.py shell
from vege.seed import seed_db
seed_db(10)  # Creates 10 random students with fake data
```

## Database Configuration

Currently using **SQLite3** (`db.sqlite3`).

## Security Notes

⚠️ **Important for Production:**
- Change `SECRET_KEY` in settings.py
- Set `DEBUG = False` in production
- Add allowed hosts to `ALLOWED_HOSTS`
- Use environment variables for sensitive data

## Dependencies

```
Django==5.2
Pillow (for image handling)
faker (for test data generation)
```

## Troubleshooting

### Common Issues

1. **"Cannot resolve keyword 'department'"**
   - Use correct field names in queries (lowercase)
   - For ForeignKey lookups: `department__department__icontains`

2. **"Cannot assign StudentID instance"**
   - Ensure you pass the model instance, not just the value
   - Example: `student_id=student_id_obj` (not just the ID)

3. **Login required error**
   - Make sure you're logged in before accessing `/receipes/`
   - Register first if you don't have an account

## License

This project is open source and available under the MIT License.