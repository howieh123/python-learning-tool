import json
from typing import Dict, Any, Optional
from src.services.progress_service import ProgressService
from src.models.user_progress import UserProgress
from datetime import datetime

# Initialize the progress service
progress_service = ProgressService()

def save_progress(progress_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Save the user's progress in a lesson or exercise.
    
    Args:
        progress_data: Dictionary containing user progress information
        
    Returns:
        Dictionary with save result
    """
    try:
        # Validate required fields
        if 'user_id' not in progress_data:
            return {
                "status": "error",
                "message": "User ID is required"
            }
            
        if 'lesson_id' not in progress_data:
            return {
                "status": "error",
                "message": "Lesson must exist"
            }
        
        # Create UserProgress object
        progress = UserProgress(
            user_id=progress_data['user_id'],
            lesson_id=progress_data['lesson_id'],
            exercise_id=progress_data.get('exercise_id'),
            completed=progress_data.get('completed', False),
            completion_date=datetime.now() if progress_data.get('completed') else None,
            attempts=progress_data.get('attempts', 0),
            last_accessed=datetime.now()
        )
        
        # Save progress
        saved_progress = progress_service.save_progress(progress)
        
        return {
            "status": "success",
            "message": "Progress saved successfully"
        }
    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }