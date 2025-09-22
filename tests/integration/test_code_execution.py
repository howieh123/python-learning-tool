import pytest
from src.api.cells import execute_cell

def test_code_execution_success():
    """Test successful code execution through the notebook service."""
    # Arrange
    cell_data = {
        "cell_id": "test_cell_1",
        "code": "x = 5\ny = 10\nprint(f'The sum is {x + y}')",
        "notebook_id": "test_notebook_1"
    }
    
    # Act
    result = execute_cell(cell_data)
    
    # Assert
    assert result["status"] == "success"
    assert "The sum is 15" in str(result["output"])

def test_code_execution_with_error():
    """Test code execution that raises an exception."""
    # Arrange
    cell_data = {
        "cell_id": "test_cell_2",
        "code": "undefined_variable + 5",
        "notebook_id": "test_notebook_1"
    }
    
    # Act
    result = execute_cell(cell_data)
    
    # Assert
    assert result["status"] == "error"
    assert "NameError" in result["error"]["type"]

def test_code_execution_empty():
    """Test execution of empty code."""
    # Arrange
    cell_data = {
        "cell_id": "test_cell_3",
        "code": "",
        "notebook_id": "test_notebook_1"
    }
    
    # Act
    result = execute_cell(cell_data)
    
    # Assert
    assert result["status"] == "success"
    assert len(result["output"]) > 0  # Empty code still produces output in our simulation