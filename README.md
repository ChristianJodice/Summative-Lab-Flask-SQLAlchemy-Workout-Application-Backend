# Workout Tracking API

## Project Description

This is a Flask-based REST API backend for a workout tracking application designed for personal trainers. The API enables tracking of workouts and their associated exercises, with support for sets, reps, and duration metrics. Exercises are reusable across multiple workouts, and the system includes comprehensive validations at the database, model, and schema levels to ensure data integrity.

## Installation Instructions

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd Summative-Lab-Flask-SQLAlchemy-Workout-Application-Backend
   ```

2. **Install dependencies using Pipenv**
   ```bash
   pipenv install
   ```

3. **Activate the virtual environment**
   ```bash
   pipenv shell
   ```

4. **Initialize the database and run migrations**
   ```bash
   cd server
   flask db init
   flask db migrate -m "Initial migration"
   flask db upgrade head
   ```

5. **Seed the database with sample data**
   ```bash
   python seed.py
   ```

## Run Instructions

To start the Flask development server:

```bash
cd server
flask run
```

Or alternatively:

```bash
cd server
python app.py
```

The API will be available at `http://localhost:5555`

## API Endpoints

### Workouts

#### GET /workouts
List all workouts.

**Response:** Returns a JSON array of all workout objects.

**Example Response:**
```json
[
  {
    "id": 1,
    "date": "2024-01-15",
    "duration_minutes": 45,
    "notes": "Morning strength training session"
  }
]
```

#### GET /workouts/<id>
Show a single workout with its associated exercises.

**Response:** Returns a JSON object containing the workout details and its associated workout exercises.

**Example Response:**
```json
{
  "id": 1,
  "date": "2024-01-15",
  "duration_minutes": 45,
  "notes": "Morning strength training session",
  "workout_exercises": [
    {
      "id": 1,
      "workout_id": 1,
      "exercise_id": 1,
      "reps": 15,
      "sets": 3,
      "duration_seconds": null
    }
  ]
}
```

#### POST /workouts
Create a new workout.

**Request Body:**
```json
{
  "date": "2024-01-20",
  "duration_minutes": 30,
  "notes": "Evening workout"
}
```

**Response:** Returns the created workout object with status code 201.

#### DELETE /workouts/<id>
Delete a workout and its associated workout exercises.

**Response:** Returns a success message with status code 200.

### Exercises

#### GET /exercises
List all exercises.

**Response:** Returns a JSON array of all exercise objects.

**Example Response:**
```json
[
  {
    "id": 1,
    "name": "Push-ups",
    "category": "Strength",
    "equipment_needed": false
  }
]
```

#### GET /exercises/<id>
Show an exercise and its associated workouts.

**Response:** Returns a JSON object containing the exercise details and its associated workout exercises.

**Example Response:**
```json
{
  "id": 1,
  "name": "Push-ups",
  "category": "Strength",
  "equipment_needed": false,
  "workout_exercises": [
    {
      "id": 1,
      "workout_id": 1,
      "exercise_id": 1,
      "reps": 15,
      "sets": 3,
      "duration_seconds": null
    }
  ]
}
```

#### POST /exercises
Create a new exercise.

**Request Body:**
```json
{
  "name": "Pull-ups",
  "category": "Strength",
  "equipment_needed": true
}
```

**Response:** Returns the created exercise object with status code 201.

#### DELETE /exercises/<id>
Delete an exercise and its associated workout exercises.

**Response:** Returns a success message with status code 200.

### Workout Exercises

#### POST /workouts/<workout_id>/exercises/<exercise_id>/workout_exercises
Add an exercise to a workout, including reps, sets, and/or duration.

**Request Body:**
```json
{
  "reps": 12,
  "sets": 3,
  "duration_seconds": null
}
```

**Note:** At least one of `reps`, `sets`, or `duration_seconds` must be provided.

**Response:** Returns the created workout exercise object with status code 201.

## Data Models

### Exercise
- `id` (integer, primary key)
- `name` (string, required)
- `category` (string, required)
- `equipment_needed` (boolean, required)

### Workout
- `id` (integer, primary key)
- `date` (date, required)
- `duration_minutes` (integer, required)
- `notes` (text, optional)

### WorkoutExercise
- `id` (integer, primary key)
- `workout_id` (foreign key to Workout)
- `exercise_id` (foreign key to Exercise)
- `reps` (integer, optional)
- `sets` (integer, optional)
- `duration_seconds` (integer, optional)

## Validations

The API includes comprehensive validations:

### Table Constraints
- Exercise name and category cannot be empty
- Workout duration must be positive
- WorkoutExercise reps, sets, and duration_seconds must be positive if provided
- WorkoutExercise must have at least one metric (reps, sets, or duration_seconds)

### Model Validations
- Exercise name and category validation (non-empty, length limits)
- Workout date validation (required, proper format)
- Workout duration validation (positive, reasonable maximum)
- WorkoutExercise metric validations (positive values if provided)

### Schema Validations
- All required fields are validated
- String length validations
- Numeric range validations
- At least one metric required for WorkoutExercise

