from flask import Flask, make_response, request, jsonify
from flask_migrate import Migrate
from models import db, Exercise, Workout, WorkoutExercise
from schemas import (
    exercise_schema, exercises_schema,
    workout_schema, workouts_schema,
    workout_exercise_schema, workout_exercises_schema
)

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

migrate = Migrate(app, db)
db.init_app(app)

# Define Routes here

# Workout endpoints

@app.route('/workouts', methods=['GET'])
def get_workouts():
    """List all workouts."""
    workouts = Workout.query.all()
    return make_response(workouts_schema.dump(workouts), 200)

@app.route('/workouts/<int:id>', methods=['GET'])
def get_workout(id):
    """Show a single workout with its associated exercises."""
    workout = Workout.query.get(id)
    if not workout:
        return make_response(jsonify({'error': 'Workout not found'}), 404)
    
    # Include workout exercises with exercise details
    workout_data = workout_schema.dump(workout)
    workout_exercises = WorkoutExercise.query.filter_by(workout_id=id).all()
    workout_data['workout_exercises'] = workout_exercises_schema.dump(workout_exercises)
    
    return make_response(jsonify(workout_data), 200)

@app.route('/workouts', methods=['POST'])
def create_workout():
    """Create a workout."""
    try:
        data = request.get_json()
        errors = workout_schema.validate(data)
        if errors:
            return make_response(jsonify({'errors': errors}), 400)
        
        validated_data = workout_schema.load(data)
        workout = Workout(
            date=validated_data['date'],
            duration_minutes=validated_data['duration_minutes'],
            notes=validated_data.get('notes')
        )
        db.session.add(workout)
        db.session.commit()
        
        return make_response(workout_schema.dump(workout), 201)
    except Exception as e:
        db.session.rollback()
        return make_response(jsonify({'error': str(e)}), 400)

@app.route('/workouts/<int:id>', methods=['DELETE'])
def delete_workout(id):
    """Delete a workout and associated WorkoutExercises."""
    workout = Workout.query.get(id)
    if not workout:
        return make_response(jsonify({'error': 'Workout not found'}), 404)
    
    # Cascade delete will handle WorkoutExercises
    db.session.delete(workout)
    db.session.commit()
    
    return make_response(jsonify({'message': 'Workout deleted successfully'}), 200)

# Exercise endpoints

@app.route('/exercises', methods=['GET'])
def get_exercises():
    """List all exercises."""
    exercises = Exercise.query.all()
    return make_response(exercises_schema.dump(exercises), 200)

@app.route('/exercises/<int:id>', methods=['GET'])
def get_exercise(id):
    """Show an exercise and associated workouts."""
    exercise = Exercise.query.get(id)
    if not exercise:
        return make_response(jsonify({'error': 'Exercise not found'}), 404)
    
    # Include workout exercises with workout details
    exercise_data = exercise_schema.dump(exercise)
    workout_exercises = WorkoutExercise.query.filter_by(exercise_id=id).all()
    exercise_data['workout_exercises'] = workout_exercises_schema.dump(workout_exercises)
    
    return make_response(jsonify(exercise_data), 200)

@app.route('/exercises', methods=['POST'])
def create_exercise():
    """Create an exercise."""
    try:
        data = request.get_json()
        errors = exercise_schema.validate(data)
        if errors:
            return make_response(jsonify({'errors': errors}), 400)
        
        validated_data = exercise_schema.load(data)
        exercise = Exercise(
            name=validated_data['name'],
            category=validated_data['category'],
            equipment_needed=validated_data['equipment_needed']
        )
        db.session.add(exercise)
        db.session.commit()
        
        return make_response(exercise_schema.dump(exercise), 201)
    except Exception as e:
        db.session.rollback()
        return make_response(jsonify({'error': str(e)}), 400)

@app.route('/exercises/<int:id>', methods=['DELETE'])
def delete_exercise(id):
    """Delete an exercise and associated WorkoutExercises."""
    exercise = Exercise.query.get(id)
    if not exercise:
        return make_response(jsonify({'error': 'Exercise not found'}), 404)
    
    # Cascade delete will handle WorkoutExercises
    db.session.delete(exercise)
    db.session.commit()
    
    return make_response(jsonify({'message': 'Exercise deleted successfully'}), 200)

# WorkoutExercise endpoints

@app.route('/workouts/<int:workout_id>/exercises/<int:exercise_id>/workout_exercises', methods=['POST'])
def add_exercise_to_workout(workout_id, exercise_id):
    """Add an exercise to a workout, including reps/sets/duration."""
    # Verify workout and exercise exist
    workout = Workout.query.get(workout_id)
    if not workout:
        return make_response(jsonify({'error': 'Workout not found'}), 404)
    
    exercise = Exercise.query.get(exercise_id)
    if not exercise:
        return make_response(jsonify({'error': 'Exercise not found'}), 404)
    
    try:
        data = request.get_json() or {}
        data['workout_id'] = workout_id
        data['exercise_id'] = exercise_id
        
        errors = workout_exercise_schema.validate(data)
        if errors:
            return make_response(jsonify({'errors': errors}), 400)
        
        validated_data = workout_exercise_schema.load(data)
        workout_exercise = WorkoutExercise(
            workout_id=validated_data['workout_id'],
            exercise_id=validated_data['exercise_id'],
            reps=validated_data.get('reps'),
            sets=validated_data.get('sets'),
            duration_seconds=validated_data.get('duration_seconds')
        )
        db.session.add(workout_exercise)
        db.session.commit()
        
        return make_response(workout_exercise_schema.dump(workout_exercise), 201)
    except Exception as e:
        db.session.rollback()
        return make_response(jsonify({'error': str(e)}), 400)

if __name__ == '__main__':
    app.run(port=5555, debug=True)

