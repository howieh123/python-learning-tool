from typing import List, Optional
from src.models.exercise import Exercise

class ExerciseService:
    """Service for managing exercises."""
    
    def __init__(self):
        self.exercises = {}  # In-memory storage for exercises
    
    def create_exercise(self, exercise: Exercise) -> Exercise:
        """Create a new exercise."""
        self.exercises[exercise.id] = exercise
        return exercise
    
    def get_exercise(self, exercise_id: str) -> Optional[Exercise]:
        """Retrieve an exercise by ID."""
        return self.exercises.get(exercise_id)
    
    def update_exercise(self, exercise_id: str, updated_exercise: Exercise) -> Optional[Exercise]:
        """Update an existing exercise."""
        if exercise_id in self.exercises:
            self.exercises[exercise_id] = updated_exercise
            return updated_exercise
        return None
    
    def delete_exercise(self, exercise_id: str) -> bool:
        """Delete an exercise by ID."""
        if exercise_id in self.exercises:
            del self.exercises[exercise_id]
            return True
        return False
    
    def list_exercises(self) -> List[Exercise]:
        """List all exercises."""
        return list(self.exercises.values())
    
    def get_exercises_by_lesson(self, lesson_id: str) -> List[Exercise]:
        """Get exercises for a specific lesson."""
        return [exercise for exercise in self.exercises.values() if exercise.lesson_id == lesson_id]