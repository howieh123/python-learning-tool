import pytest
from src.api.cells import execute_cell

def test_execute_cell_success():
    """Test successful execution of a cell with valid code."""
    # Arrange
    cell_data = {
        "cell_id": "test_cell_1",
        "code": "print('Hello, World!')",
        "notebook_id": "test_notebook_1"
    }
    
    # Act
    result = execute_cell(cell_data)
    
    # Assert
    assert result["cell_id"] == "test_cell_1"
    assert result["status"] == "success"
    assert "Hello, World!" in str(result["output"])

def test_execute_cell_invalid_syntax():
    """Test execution of a cell with invalid Python syntax."""
    # Arrange
    cell_data = {
        "cell_id": "test_cell_2",
        "code": "print('Hello, World!'",
        "notebook_id": "test_notebook_1"
    }
    
    # Act
    result = execute_cell(cell_data)
    
    # Assert
    assert result["cell_id"] == "test_cell_2"
    assert result["status"] == "error"
    assert "SyntaxError" in result["error"]["type"]

def test_execute_cell_missing_fields():
    """Test execution of a cell with missing required fields."""
    # Arrange
    cell_data = {
        "code": "print('Hello, World!')"
        # Missing cell_id and notebook_id
    }
    
    # Act
    result = execute_cell(cell_data)
    
    # Assert
    assert result["status"] == "error"
    assert "Missing required field" in result["error"]["message"]