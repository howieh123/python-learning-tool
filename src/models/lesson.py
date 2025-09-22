from dataclasses import dataclass
from typing import List, Optional

@dataclass
class Lesson:
    """A structured learning module that contains explanations, examples, and exercises."""
    id: str
    title: str
    content: str  # Markdown content with explanations and examples
    difficulty_level: str  # Beginner/Intermediate/Advanced
    estimated_time: int  # Estimated time to complete the lesson (in minutes)
    prerequisites: List[str]  # List of lesson IDs that should be completed before this one
    exercise_ids: List[str]  # List of exercise IDs associated with this lesson

    def __post_init__(self):
        if self.difficulty_level not in ["Beginner", "Intermediate", "Advanced"]:
            raise ValueError("difficulty_level must be 'Beginner', 'Intermediate', or 'Advanced'")
        if self.estimated_time < 0:
            raise ValueError("estimated_time must be non-negative")