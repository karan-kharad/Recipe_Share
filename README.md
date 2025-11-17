# RecipeBook

A small Django project for managing recipes and some sample models.

Project layout
- core/        — Django project (settings, urls, manage.py)
- vege/         main app (recipes, students, seed script)
- home/         simple models (Person, Car)
- public/       media/uploads
- db.sqlite3    SQLite database
- env/          virtualenv (ignored)

Quick start (Windows PowerShell)
1. Open project root:
   cd C:\Users\msi-pc\Desktop\MyTest

2. Activate venv:
   env\Scripts\activate

3. Install deps:
   pip install django faker pillow

4. Migrate and run:
   python manage.py migrate
   python manage.py runserver

Seed students:
python manage.py shell
from vege.seed import seed_db
seed_db(10)

Notes
- Use correct model field names in queries (e.g. Student.objects.filter(department__department__icontains='x'))
- Ensure you pass related model instances for FK/OneToOne fields (e.g. student_id=student_id_obj)
