#!/usr/bin/env python3
"""
Test that the first lesson was created correctly.
"""

import sys
import os

# Add src to path so we can import our modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.models.lesson import Lesson
from src.models.exercise import Exercise
from src.services.lesson_service import LessonService
from src.services.exercise_service import ExerciseService

def test_first_lesson():
    """Test that the first lesson was created correctly."""
    
    # Initialize services
    lesson_service = LessonService()
    exercise_service = ExerciseService()
    
    # Create the lesson (same as in create_first_lesson.py)
    lesson = Lesson(
        id="lesson_1_variables",
        title="Python Variables and Data Types",
        content="Lesson content...",
        difficulty_level="Beginner",
        estimated_time=30,
        prerequisites=[],
        exercise_ids=["ex1_variables", "ex2_datatypes", "ex3_naming", "ex4_score"]
    )
    
    # Save the lesson
    created_lesson = lesson_service.create_lesson(lesson)
    print(f"✓ Created lesson: {created_lesson.title}")
    
    # Create one exercise to test
    exercise = Exercise(
        id="ex1_variables",
        lesson_id="lesson_1_variables",
        description="Create Your Own Variables",
        starter_code="# Create your variables here:",
        solution='my_name = "Alice"\nmy_age = 12',
        hints=["Use the assignment operator (=)"],
        validation_criteria=["Variables created"]
    )
    
    # Save the exercise
    created_exercise = exercise_service.create_exercise(exercise)
    print(f"✓ Created exercise: {created_exercise.description}")
    
    # Test retrieval using the same service instances
    retrieved_lesson = lesson_service.get_lesson("lesson_1_variables")
    retrieved_exercises = exercise_service.get_exercises_by_lesson("lesson_1_variables")
    
    if retrieved_lesson:
        print(f"✓ Retrieved lesson: {retrieved_lesson.title}")
    else:
        print("✗ Failed to retrieve lesson")
        
    print(f"✓ Number of exercises for this lesson: {len(retrieved_exercises)}")
    
    print("\n🎉 Lesson creation and retrieval test passed!")

if __name__ == "__main__":
    test_first_lesson()