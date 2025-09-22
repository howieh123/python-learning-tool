from dataclasses import dataclass
from typing import List, Optional

@dataclass
class Exercise:
    """A coding challenge that tests the user's understanding of a concept."""
    id: str
    lesson_id: str  # Reference to the parent Lesson
    description: str  # Problem statement and instructions
    starter_code: str  # Initial code template for the exercise
    solution: str  # Reference solution for validation
    hints: List[str]  # List of hints to help users who are stuck
    validation_criteria: List[str]  # Rules for checking exercise completion