import pytest
from src.services.progress_service import ProgressService

# Initialize the progress service
progress_service = ProgressService()

def test_progress_tracking_save_and_retrieve():
    """Test saving and retrieving user progress."""
    # Arrange
    user_id = "test_user_1"
    lesson_id = "lesson_1"
    progress_data = {
        "user_id": user_id,
        "lesson_id": lesson_id,
        "exercise_id": "exercise_1",
        "completed": True,
        "attempts": 3
    }
    
    # Act - Save progress
    from src.models.user_progress import UserProgress
    from datetime import datetime
    progress = UserProgress(
        user_id=user_id,
        lesson_id=lesson_id,
        exercise_id="exercise_1",
        completed=True,
        completion_date=datetime.now(),
        attempts=3,
        last_accessed=datetime.now()
    )
    save_result = progress_service.save_progress(progress)
    
    # Act - Retrieve progress
    retrieved_progress = progress_service.get_progress(user_id, lesson_id)
    
    # Assert
    assert save_result is not None
    assert retrieved_progress is not None
    assert retrieved_progress.completed == True
    assert retrieved_progress.attempts == 3

def test_progress_tracking_update_existing():
    """Test updating existing progress."""
    # Arrange
    user_id = "test_user_2"
    lesson_id = "lesson_2"
    from src.models.user_progress import UserProgress
    from datetime import datetime
    
    initial_progress = UserProgress(
        user_id=user_id,
        lesson_id=lesson_id,
        exercise_id="exercise_1",
        completed=False,
        completion_date=None,
        attempts=1,
        last_accessed=datetime.now()
    )
    
    updated_progress = UserProgress(
        user_id=user_id,
        lesson_id=lesson_id,
        exercise_id="exercise_1",
        completed=True,
        completion_date=datetime.now(),
        attempts=2,
        last_accessed=datetime.now()
    )
    
    # Act - Save initial progress
    progress_service.save_progress(initial_progress)
    
    # Act - Update progress
    update_result = progress_service.save_progress(updated_progress)
    
    # Act - Retrieve updated progress
    retrieved_progress = progress_service.get_progress(user_id, lesson_id)
    
    # Assert
    assert update_result is not None
    assert retrieved_progress.completed == True
    assert retrieved_progress.attempts == 2