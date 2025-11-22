#!/usr/bin/env python3

from app import app
from models import db, Exercise, Workout, WorkoutExercise
from datetime import date

with app.app_context():
    # Clear existing data
    print("Clearing existing data...")
    WorkoutExercise.query.delete()
    Workout.query.delete()
    Exercise.query.delete()
    db.session.commit()
    
    # Create exercises
    print("Creating exercises...")
    exercises = [
        Exercise(
            name="Push-ups",
            category="Strength",
            equipment_needed=False
        ),
        Exercise(
            name="Squats",
            category="Strength",
            equipment_needed=False
        ),
        Exercise(
            name="Bench Press",
            category="Strength",
            equipment_needed=True
        ),
        Exercise(
            name="Running",
            category="Cardio",
            equipment_needed=False
        ),
        Exercise(
            name="Plank",
            category="Core",
            equipment_needed=False
        ),
        Exercise(
            name="Deadlift",
            category="Strength",
            equipment_needed=True
        ),
        Exercise(
            name="Cycling",
            category="Cardio",
            equipment_needed=True
        ),
        Exercise(
            name="Burpees",
            category="Cardio",
            equipment_needed=False
        )
    ]
    
    for exercise in exercises:
        db.session.add(exercise)
    db.session.commit()
    
    # Create workouts
    print("Creating workouts...")
    workouts = [
        Workout(
            date=date(2024, 1, 15),
            duration_minutes=45,
            notes="Morning strength training session"
        ),
        Workout(
            date=date(2024, 1, 16),
            duration_minutes=30,
            notes="Cardio day"
        ),
        Workout(
            date=date(2024, 1, 17),
            duration_minutes=60,
            notes="Full body workout"
        ),
        Workout(
            date=date(2024, 1, 18),
            duration_minutes=20,
            notes="Quick core session"
        )
    ]
    
    for workout in workouts:
        db.session.add(workout)
    db.session.commit()
    
    # Create workout exercises (linking exercises to workouts)
    print("Creating workout exercises...")
    workout_exercises = [
        # Workout 1 (Morning strength training)
        WorkoutExercise(
            workout_id=1,
            exercise_id=1,  # Push-ups
            reps=15,
            sets=3
        ),
        WorkoutExercise(
            workout_id=1,
            exercise_id=2,  # Squats
            reps=20,
            sets=3
        ),
        WorkoutExercise(
            workout_id=1,
            exercise_id=3,  # Bench Press
            reps=10,
            sets=4
        ),
        # Workout 2 (Cardio day)
        WorkoutExercise(
            workout_id=2,
            exercise_id=4,  # Running
            duration_seconds=1800  # 30 minutes
        ),
        WorkoutExercise(
            workout_id=2,
            exercise_id=8,  # Burpees
            reps=10,
            sets=5
        ),
        # Workout 3 (Full body workout)
        WorkoutExercise(
            workout_id=3,
            exercise_id=2,  # Squats
            reps=15,
            sets=4
        ),
        WorkoutExercise(
            workout_id=3,
            exercise_id=6,  # Deadlift
            reps=8,
            sets=4
        ),
        WorkoutExercise(
            workout_id=3,
            exercise_id=1,  # Push-ups
            reps=12,
            sets=4
        ),
        WorkoutExercise(
            workout_id=3,
            exercise_id=5,  # Plank
            duration_seconds=60,
            sets=3
        ),
        # Workout 4 (Quick core session)
        WorkoutExercise(
            workout_id=4,
            exercise_id=5,  # Plank
            duration_seconds=45,
            sets=4
        ),
        WorkoutExercise(
            workout_id=4,
            exercise_id=1,  # Push-ups
            reps=10,
            sets=2
        )
    ]
    
    for workout_exercise in workout_exercises:
        db.session.add(workout_exercise)
    db.session.commit()
    
    print("Seed data created successfully!")
    print(f"Created {len(exercises)} exercises")
    print(f"Created {len(workouts)} workouts")
    print(f"Created {len(workout_exercises)} workout exercises")

