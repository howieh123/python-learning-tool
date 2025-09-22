from typing import List, Optional
from src.models.lesson import Lesson

class LessonService:
    """Service for managing lessons."""
    
    def __init__(self):
        self.lessons = {}  # In-memory storage for lessons
    
    def create_lesson(self, lesson: Lesson) -> Lesson:
        """Create a new lesson."""
        self.lessons[lesson.id] = lesson
        return lesson
    
    def get_lesson(self, lesson_id: str) -> Optional[Lesson]:
        """Retrieve a lesson by ID."""
        return self.lessons.get(lesson_id)
    
    def update_lesson(self, lesson_id: str, updated_lesson: Lesson) -> Optional[Lesson]:
        """Update an existing lesson."""
        if lesson_id in self.lessons:
            self.lessons[lesson_id] = updated_lesson
            return updated_lesson
        return None
    
    def delete_lesson(self, lesson_id: str) -> bool:
        """Delete a lesson by ID."""
        if lesson_id in self.lessons:
            del self.lessons[lesson_id]
            return True
        return False
    
    def list_lessons(self) -> List[Lesson]:
        """List all lessons."""
        return list(self.lessons.values())
    
    def get_lessons_by_difficulty(self, difficulty: str) -> List[Lesson]:
        """Get lessons filtered by difficulty level."""
        return [lesson for lesson in self.lessons.values() if lesson.difficulty_level == difficulty]