from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class UserProgress:
    """Tracks which lessons a user has completed and their performance."""
    user_id: str  # Identifier for the user (could be local or system-based)
    lesson_id: str  # Reference to the Lesson
    exercise_id: Optional[str]  # Reference to the Exercise (if tracking at exercise level)
    completed: bool  # Boolean indicating if the lesson/exercise is completed
    completion_date: Optional[datetime]  # Date when marked as completed
    attempts: int  # Number of attempts made
    last_accessed: datetime  # Timestamp of last interaction