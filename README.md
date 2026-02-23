# Gym Planner

Django web application for planning workouts and exercises with PostgreSQL.

## Features
- Create workouts
- Add exercises
- View exercise details
- Dashboard and statistics
- PostgreSQL integration

## Tech Stack
- Python
- Django
- PostgreSQL
- HTML/CSS

## Installation

Clone repository:

git clone https://github.com/bazarr32/gym_planner.git

Enter folder:

cd gym_planner

Create virtual environment:

python -m venv venv
venv\Scripts\activate

Install requirements:

pip install -r requirements.txt

Create PostgreSQL database:

gym_planner_db

Create .env file:

SECRET_KEY=your_secret_key
DEBUG=True
DB_NAME=gym_planner_db
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432

Run migrations:

python manage.py migrate

Run server:

python manage.py runserver

Open:

http://127.0.0.1:8000/

## Author
Martin Hristov