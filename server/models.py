from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import validates
from sqlalchemy import CheckConstraint
from datetime import date

db = SQLAlchemy()

# Define Models here

class Exercise(db.Model):
    """Exercise model representing a reusable exercise."""
    __tablename__ = 'exercises'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    category = db.Column(db.String(50), nullable=False)
    equipment_needed = db.Column(db.Boolean, nullable=False, default=False)
    
    # Relationships
    workout_exercises = db.relationship('WorkoutExercise', back_populates='exercise', cascade='all, delete-orphan')
    
    # Table constraints
    __table_args__ = (
        CheckConstraint("length(name) > 0", name="check_name_not_empty"),
        CheckConstraint("length(category) > 0", name="check_category_not_empty"),
    )
    
    # Model validations
    @validates('name')
    def validate_name(self, key, name):
        if not name or len(name.strip()) == 0:
            raise ValueError("Exercise name cannot be empty")
        if len(name) > 100:
            raise ValueError("Exercise name must be 100 characters or less")
        return name.strip()
    
    @validates('category')
    def validate_category(self, key, category):
        if not category or len(category.strip()) == 0:
            raise ValueError("Exercise category cannot be empty")
        if len(category) > 50:
            raise ValueError("Exercise category must be 50 characters or less")
        return category.strip()
    
    def __repr__(self):
        return f'<Exercise {self.id}: {self.name}>'


class Workout(db.Model):
    """Workout model representing a workout session."""
    __tablename__ = 'workouts'
    
    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.Date, nullable=False)
    duration_minutes = db.Column(db.Integer, nullable=False)
    notes = db.Column(db.Text)
    
    # Relationships
    workout_exercises = db.relationship('WorkoutExercise', back_populates='workout', cascade='all, delete-orphan')
    
    # Table constraints
    __table_args__ = (
        CheckConstraint("duration_minutes > 0", name="check_duration_positive"),
    )
    
    # Model validations
    @validates('date')
    def validate_date(self, key, date_value):
        if date_value is None:
            raise ValueError("Workout date is required")
        if isinstance(date_value, str):
            try:
                date_value = date.fromisoformat(date_value)
            except ValueError:
                raise ValueError("Date must be in YYYY-MM-DD format")
        return date_value
    
    @validates('duration_minutes')
    def validate_duration(self, key, duration):
        if duration is None:
            raise ValueError("Duration is required")
        if duration <= 0:
            raise ValueError("Duration must be greater than 0")
        if duration > 1440:  # 24 hours
            raise ValueError("Duration cannot exceed 1440 minutes (24 hours)")
        return duration
    
    def __repr__(self):
        return f'<Workout {self.id}: {self.date}>'


class WorkoutExercise(db.Model):
    """Join table model representing an exercise within a workout."""
    __tablename__ = 'workout_exercises'
    
    id = db.Column(db.Integer, primary_key=True)
    workout_id = db.Column(db.Integer, db.ForeignKey('workouts.id'), nullable=False)
    exercise_id = db.Column(db.Integer, db.ForeignKey('exercises.id'), nullable=False)
    reps = db.Column(db.Integer)
    sets = db.Column(db.Integer)
    duration_seconds = db.Column(db.Integer)
    
    # Relationships
    workout = db.relationship('Workout', back_populates='workout_exercises')
    exercise = db.relationship('Exercise', back_populates='workout_exercises')
    
    # Table constraints
    __table_args__ = (
        CheckConstraint("reps IS NULL OR reps > 0", name="check_reps_positive"),
        CheckConstraint("sets IS NULL OR sets > 0", name="check_sets_positive"),
        CheckConstraint("duration_seconds IS NULL OR duration_seconds > 0", name="check_duration_seconds_positive"),
        CheckConstraint("(reps IS NOT NULL) OR (sets IS NOT NULL) OR (duration_seconds IS NOT NULL)", 
                       name="check_at_least_one_metric"),
    )
    
    # Model validations
    @validates('reps')
    def validate_reps(self, key, reps):
        if reps is not None and reps <= 0:
            raise ValueError("Reps must be greater than 0 if provided")
        return reps
    
    @validates('sets')
    def validate_sets(self, key, sets):
        if sets is not None and sets <= 0:
            raise ValueError("Sets must be greater than 0 if provided")
        return sets
    
    @validates('duration_seconds')
    def validate_duration_seconds(self, key, duration_seconds):
        if duration_seconds is not None and duration_seconds <= 0:
            raise ValueError("Duration in seconds must be greater than 0 if provided")
        return duration_seconds
    
    def __init__(self, **kwargs):
        # Validate that at least one metric is provided before initialization
        reps = kwargs.get('reps')
        sets = kwargs.get('sets')
        duration_seconds = kwargs.get('duration_seconds')
        if not reps and not sets and not duration_seconds:
            raise ValueError("At least one of reps, sets, or duration_seconds must be provided")
        super(WorkoutExercise, self).__init__(**kwargs)
    
    def __repr__(self):
        return f'<WorkoutExercise {self.id}: Workout {self.workout_id} - Exercise {self.exercise_id}>'

