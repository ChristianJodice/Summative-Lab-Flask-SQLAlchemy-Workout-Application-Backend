from marshmallow import Schema, fields, validate, ValidationError, validates_schema

# Define Schemas here

class ExerciseSchema(Schema):
    """Schema for Exercise serialization and deserialization."""
    id = fields.Int(dump_only=True)
    name = fields.Str(required=True, validate=validate.Length(min=1, max=100))
    category = fields.Str(required=True, validate=validate.Length(min=1, max=50))
    equipment_needed = fields.Bool(required=True)
    
    # Schema validations
    @validates_schema
    def validate_name_not_empty(self, data, **kwargs):
        if 'name' in data and (not data['name'] or len(data['name'].strip()) == 0):
            raise ValidationError("Exercise name cannot be empty", 'name')
    
    @validates_schema
    def validate_category_not_empty(self, data, **kwargs):
        if 'category' in data and (not data['category'] or len(data['category'].strip()) == 0):
            raise ValidationError("Exercise category cannot be empty", 'category')


class WorkoutSchema(Schema):
    """Schema for Workout serialization and deserialization."""
    id = fields.Int(dump_only=True)
    date = fields.Date(required=True)
    duration_minutes = fields.Int(required=True, validate=validate.Range(min=1, max=1440))
    notes = fields.Str(allow_none=True)
    
    # Schema validations
    @validates_schema
    def validate_duration_positive(self, data, **kwargs):
        if 'duration_minutes' in data and data['duration_minutes'] <= 0:
            raise ValidationError("Duration must be greater than 0", 'duration_minutes')
    
    @validates_schema
    def validate_date_present(self, data, **kwargs):
        if 'date' not in data or data['date'] is None:
            raise ValidationError("Workout date is required", 'date')


class WorkoutExerciseSchema(Schema):
    """Schema for WorkoutExercise serialization and deserialization."""
    id = fields.Int(dump_only=True)
    workout_id = fields.Int(required=True)
    exercise_id = fields.Int(required=True)
    reps = fields.Int(allow_none=True, validate=validate.Range(min=1))
    sets = fields.Int(allow_none=True, validate=validate.Range(min=1))
    duration_seconds = fields.Int(allow_none=True, validate=validate.Range(min=1))
    
    # Nested relationships
    workout = fields.Nested(WorkoutSchema, dump_only=True)
    exercise = fields.Nested(ExerciseSchema, dump_only=True)
    
    # Schema validations
    @validates_schema
    def validate_at_least_one_metric(self, data, **kwargs):
        reps = data.get('reps')
        sets = data.get('sets')
        duration_seconds = data.get('duration_seconds')
        if not reps and not sets and not duration_seconds:
            raise ValidationError("At least one of reps, sets, or duration_seconds must be provided")
    
    @validates_schema
    def validate_positive_values(self, data, **kwargs):
        if 'reps' in data and data['reps'] is not None and data['reps'] <= 0:
            raise ValidationError("Reps must be greater than 0 if provided", 'reps')
        if 'sets' in data and data['sets'] is not None and data['sets'] <= 0:
            raise ValidationError("Sets must be greater than 0 if provided", 'sets')
        if 'duration_seconds' in data and data['duration_seconds'] is not None and data['duration_seconds'] <= 0:
            raise ValidationError("Duration in seconds must be greater than 0 if provided", 'duration_seconds')


# Schema instances
exercise_schema = ExerciseSchema()
exercises_schema = ExerciseSchema(many=True)
workout_schema = WorkoutSchema()
workouts_schema = WorkoutSchema(many=True)
workout_exercise_schema = WorkoutExerciseSchema()
workout_exercises_schema = WorkoutExerciseSchema(many=True)
