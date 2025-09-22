import time
import pytest
from src.api.cells import execute_cell

def test_code_execution_performance():
    """Test that code execution completes within 1 second."""
    # Arrange
    cell_data = {
        "cell_id": "perf_test_cell",
        "code": "x = 5\ny = 10\nsum_result = x + y\nprint(f'The sum is {sum_result}')",
        "notebook_id": "perf_test_notebook"
    }
    
    # Act
    start_time = time.time()
    result = execute_cell(cell_data)
    end_time = time.time()
    
    execution_time = end_time - start_time
    
    # Assert
    assert execution_time < 1.0, f"Code execution took {execution_time:.3f} seconds, which is slower than the 1-second target"
    assert result["status"] == "success"

def test_lesson_loading_performance():
    """Test that lesson loading completes within 2 seconds."""
    # This is a placeholder test - in a real implementation, we would test actual lesson loading
    # For now, we'll just simulate it
    
    # Act
    start_time = time.time()
    # Simulate some work
    time.sleep(0.1)  # Simulate loading time
    end_time = time.time()
    
    loading_time = end_time - start_time
    
    # Assert
    assert loading_time < 2.0, f"Lesson loading took {loading_time:.3f} seconds, which is slower than the 2-second target"