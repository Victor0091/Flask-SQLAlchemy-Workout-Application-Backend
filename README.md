# Workout Tracker API

## Project Description

This is a Flask REST API backend for a Workout Tracking Application.  
It allows users to create workouts, manage exercises, and link exercises to workouts with performance data such as sets, reps, and duration.

The system is built using Flask, SQLAlchemy, and Marshmallow and follows RESTful API principles. It demonstrates full CRUD operations, relational database design, and data validation.

## Features

- Create, view, and delete workouts
- Create, view, and delete exercises
- Link exercises to workouts (many-to-many relationship)
- Store workout performance data (sets, reps, duration)
- Data validation using models and schemas
- Database seeding for testing
- RESTful API structure

## Tech Stack

- Python 3.8+
- Flask
- Flask-SQLAlchemy
- Flask-Migrate
- Marshmallow
- SQLite

## Project Structure

server/
│── app.py
│── models.py
│── schemas.py
│── seed.py


## Installation Instructions

```bash
git clone <your-repo-url>
cd <project-folder>

pipenv install

pipenv shell

flask db init
flask db migrate -m "initial migration"
flask db upgrade

python seed.py

python app.py

##  Testing the API (Manual)

curl http://127.0.0.1:5555/workouts


curl http://127.0.0.1:5555/exercises


curl -X POST http://127.0.0.1:5555/workouts \
-H "Content-Type: application/json" \
-d '{"date":"2026-04-10","duration_minutes":45,"notes":"Morning workout"}'


curl -X POST http://127.0.0.1:5555/workouts/1/exercises/1/workout_exercises \
-H "Content-Type: application/json" \
-d '{"sets":3,"reps":12}'