import pytest
from src.api.progress import save_progress

def test_save_progress_success():
    """Test successful saving of user progress."""
    # Arrange
    progress_data = {
        "user_id": "user_123",
        "lesson_id": "lesson_1",
        "exercise_id": "exercise_1",
        "completed": True,
        "attempts": 2
    }
    
    # Act
    result = save_progress(progress_data)
    
    # Assert
    assert result["status"] == "success"
    assert "Progress saved successfully" in result["message"]

def test_save_progress_missing_lesson():
    """Test saving progress with missing lesson."""
    # Arrange
    progress_data = {
        "user_id": "user_123",
        "completed": True,
        "attempts": 1
        # Missing lesson_id
    }
    
    # Act
    result = save_progress(progress_data)
    
    # Assert
    assert result["status"] == "error"
    assert "Lesson must exist" in result["message"]

def test_save_progress_optional_exercise():
    """Test saving progress without exercise_id (optional field)."""
    # Arrange
    progress_data = {
        "user_id": "user_123",
        "lesson_id": "lesson_1",
        "completed": False,
        "attempts": 1
        # exercise_id is optional
    }
    
    # Act
    result = save_progress(progress_data)
    
    # Assert
    assert result["status"] == "success"
    assert "Progress saved successfully" in result["message"]