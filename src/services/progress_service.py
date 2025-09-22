from typing import List, Optional
from src.models.user_progress import UserProgress

class ProgressService:
    """Service for managing user progress."""
    
    def __init__(self):
        self.progress_records = {}  # In-memory storage for progress records
    
    def save_progress(self, progress: UserProgress) -> UserProgress:
        """Save user progress."""
        key = f"{progress.user_id}_{progress.lesson_id}"
        if progress.exercise_id:
            key += f"_{progress.exercise_id}"
        self.progress_records[key] = progress
        return progress
    
    def get_progress(self, user_id: str, lesson_id: str, exercise_id: Optional[str] = None) -> Optional[UserProgress]:
        """Retrieve user progress for a lesson or exercise."""
        key = f"{user_id}_{lesson_id}"
        if exercise_id:
            key += f"_{exercise_id}"
        return self.progress_records.get(key)
    
    def update_progress(self, progress: UserProgress) -> Optional[UserProgress]:
        """Update existing user progress."""
        key = f"{progress.user_id}_{progress.lesson_id}"
        if progress.exercise_id:
            key += f"_{progress.exercise_id}"
        if key in self.progress_records:
            self.progress_records[key] = progress
            return progress
        return None
    
    def list_user_progress(self, user_id: str) -> List[UserProgress]:
        """List all progress records for a user."""
        return [progress for key, progress in self.progress_records.items() if key.startswith(f"{user_id}_")]