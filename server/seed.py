from app import app
from models import db, Workout, Exercise, WorkoutExercise
from datetime import date

with app.app_context():
    db.drop_all()
    db.create_all()

    e1 = Exercise(name="Push Ups", category="Strength", equipment_needed=False)
    e2 = Exercise(name="Squats", category="Strength", equipment_needed=False)
    e3 = Exercise(name="Running", category="Cardio", equipment_needed=False)

    w1 = Workout(date=date(2026, 4, 10), duration_minutes=45, notes="Morning workout")
    w2 = Workout(date=date(2026, 4, 11), duration_minutes=30, notes="Cardio day")

    db.session.add_all([e1, e2, e3, w1, w2])
    db.session.commit()

    we1 = WorkoutExercise(workout_id=w1.id, exercise_id=e1.id, sets=3, reps=15)
    we2 = WorkoutExercise(workout_id=w1.id, exercise_id=e2.id, sets=4, reps=20)
    we3 = WorkoutExercise(workout_id=w2.id, exercise_id=e3.id, duration_seconds=900)

    db.session.add_all([we1, we2, we3])
    db.session.commit()

    print("Database seeded!")