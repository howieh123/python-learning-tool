from typing import List, Dict, Any
from src.models.lesson import Lesson
from src.services.lesson_service import LessonService

class LessonNavigator:
    """Implement lesson navigation interface."""
    
    def __init__(self, lesson_service: LessonService):
        self.lesson_service = lesson_service
    
    def get_lesson_list(self) -> List[Dict[str, Any]]:
        """
        Get a list of all lessons for navigation.
        
        Returns:
            List of lesson information for navigation
        """
        lessons = self.lesson_service.list_lessons()
        lesson_list = []
        
        for lesson in lessons:
            lesson_info = {
                "id": lesson.id,
                "title": lesson.title,
                "difficulty": lesson.difficulty_level,
                "estimated_time": lesson.estimated_time,
                "completed": False  # This would be determined by checking user progress
            }
            lesson_list.append(lesson_info)
        
        return lesson_list
    
    def get_lesson_hierarchy(self) -> Dict[str, Any]:
        """
        Get lessons organized by difficulty level.
        
        Returns:
            Dictionary with lessons organized by difficulty
        """
        beginner_lessons = self.lesson_service.get_lessons_by_difficulty("Beginner")
        intermediate_lessons = self.lesson_service.get_lessons_by_difficulty("Intermediate")
        advanced_lessons = self.lesson_service.get_lessons_by_difficulty("Advanced")
        
        return {
            "Beginner": [
                {
                    "id": lesson.id,
                    "title": lesson.title,
                    "estimated_time": lesson.estimated_time
                }
                for lesson in beginner_lessons
            ],
            "Intermediate": [
                {
                    "id": lesson.id,
                    "title": lesson.title,
                    "estimated_time": lesson.estimated_time
                }
                for lesson in intermediate_lessons
            ],
            "Advanced": [
                {
                    "id": lesson.id,
                    "title": lesson.title,
                    "estimated_time": lesson.estimated_time
                }
                for lesson in advanced_lessons
            ]
        }
    
    def get_next_lesson(self, current_lesson_id: str) -> Optional[Dict[str, Any]]:
        """
        Get the next lesson based on prerequisites.
        
        Args:
            current_lesson_id: ID of the current lesson
            
        Returns:
            Information about the next lesson, or None if no next lesson
        """
        current_lesson = self.lesson_service.get_lesson(current_lesson_id)
        if not current_lesson:
            return None
        
        # In a real implementation, this would determine the next lesson based on
        # prerequisites and user progress. For now, we'll just return the first
        # lesson that has the current lesson as a prerequisite.
        all_lessons = self.lesson_service.list_lessons()
        for lesson in all_lessons:
            if current_lesson_id in lesson.prerequisites:
                return {
                    "id": lesson.id,
                    "title": lesson.title,
                    "difficulty": lesson.difficulty_level
                }
        
        return None