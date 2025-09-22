import json
import os
from typing import Dict, Any, Optional
from src.models.lesson import Lesson
from src.models.exercise import Exercise
from src.models.user_progress import UserProgress
from src.models.notebook_cell import NotebookCell

class FileStorage:
    """Connect models to local file storage."""
    
    def __init__(self, base_path: str = "data"):
        self.base_path = base_path
        self._ensure_directories()
    
    def _ensure_directories(self):
        """Ensure all required directories exist."""
        directories = [
            self.base_path,
            f"{self.base_path}/lessons",
            f"{self.base_path}/exercises",
            f"{self.base_path}/progress",
            f"{self.base_path}/cells"
        ]
        
        for directory in directories:
            os.makedirs(directory, exist_ok=True)
    
    def save_lesson(self, lesson: Lesson) -> bool:
        """Save a lesson to file."""
        try:
            file_path = f"{self.base_path}/lessons/{lesson.id}.json"
            with open(file_path, 'w') as f:
                json.dump(lesson.__dict__, f, default=str)
            return True
        except Exception:
            return False
    
    def load_lesson(self, lesson_id: str) -> Optional[Lesson]:
        """Load a lesson from file."""
        try:
            file_path = f"{self.base_path}/lessons/{lesson_id}.json"
            if not os.path.exists(file_path):
                return None
            
            with open(file_path, 'r') as f:
                data = json.load(f)
                # Convert datetime strings back to datetime objects if needed
                return Lesson(**data)
        except Exception:
            return None
    
    def save_exercise(self, exercise: Exercise) -> bool:
        """Save an exercise to file."""
        try:
            file_path = f"{self.base_path}/exercises/{exercise.id}.json"
            with open(file_path, 'w') as f:
                json.dump(exercise.__dict__, f)
            return True
        except Exception:
            return False
    
    def load_exercise(self, exercise_id: str) -> Optional[Exercise]:
        """Load an exercise from file."""
        try:
            file_path = f"{self.base_path}/exercises/{exercise_id}.json"
            if not os.path.exists(file_path):
                return None
            
            with open(file_path, 'r') as f:
                data = json.load(f)
                return Exercise(**data)
        except Exception:
            return None
    
    def save_progress(self, progress: UserProgress) -> bool:
        """Save user progress to file."""
        try:
            key = f"{progress.user_id}_{progress.lesson_id}"
            if progress.exercise_id:
                key += f"_{progress.exercise_id}"
            
            file_path = f"{self.base_path}/progress/{key}.json"
            with open(file_path, 'w') as f:
                json.dump(progress.__dict__, f, default=str)
            return True
        except Exception:
            return False
    
    def load_progress(self, user_id: str, lesson_id: str, exercise_id: Optional[str] = None) -> Optional[UserProgress]:
        """Load user progress from file."""
        try:
            key = f"{user_id}_{lesson_id}"
            if exercise_id:
                key += f"_{exercise_id}"
            
            file_path = f"{self.base_path}/progress/{key}.json"
            if not os.path.exists(file_path):
                return None
            
            with open(file_path, 'r') as f:
                data = json.load(f)
                # Convert datetime strings back to datetime objects if needed
                return UserProgress(**data)
        except Exception:
            return None
    
    def save_cell(self, cell: NotebookCell) -> bool:
        """Save a notebook cell to file."""
        try:
            file_path = f"{self.base_path}/cells/{cell.id}.json"
            with open(file_path, 'w') as f:
                json.dump(cell.__dict__, f, default=str)
            return True
        except Exception:
            return False
    
    def load_cell(self, cell_id: str) -> Optional[NotebookCell]:
        """Load a notebook cell from file."""
        try:
            file_path = f"{self.base_path}/cells/{cell_id}.json"
            if not os.path.exists(file_path):
                return None
            
            with open(file_path, 'r') as f:
                data = json.load(f)
                # Convert datetime strings back to datetime objects if needed
                return NotebookCell(**data)
        except Exception:
            return None