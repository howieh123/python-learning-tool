import pytest
from src.validation.code_validation import validate_code_syntax, validate_cell_data

def test_validate_code_syntax_valid():
    """Test validation of valid Python code."""
    # Arrange
    code = "x = 5\ny = 10\nprint(x + y)"
    
    # Act
    result = validate_code_syntax(code)
    
    # Assert
    assert result["valid"] == True
    assert len(result["errors"]) == 0

def test_validate_code_syntax_invalid():
    """Test validation of invalid Python code."""
    # Arrange
    code = "x = 5\ny = 10\nprint(x + y"  # Missing closing parenthesis
    
    # Act
    result = validate_code_syntax(code)
    
    # Assert
    assert result["valid"] == False
    assert len(result["errors"]) > 0
    assert result["errors"][0]["type"] == "SyntaxError"

def test_validate_cell_data_valid():
    """Test validation of valid cell data."""
    # Arrange
    cell_data = {
        "cell_id": "test_cell_1",
        "code": "print('Hello, World!')",
        "notebook_id": "test_notebook_1"
    }
    
    # Act
    result = validate_cell_data(cell_data)
    
    # Assert
    assert result["valid"] == True
    assert len(result["errors"]) == 0

def test_validate_cell_data_missing_fields():
    """Test validation of cell data with missing fields."""
    # Arrange
    cell_data = {
        "code": "print('Hello, World!')"
        # Missing cell_id and notebook_id
    }
    
    # Act
    result = validate_cell_data(cell_data)
    
    # Assert
    assert result["valid"] == False
    assert len(result["errors"]) > 0
    assert "Missing required field: cell_id" in str(result["errors"])
    assert "Missing required field: notebook_id" in str(result["errors"])

def test_validate_cell_data_invalid_syntax():
    """Test validation of cell data with invalid code syntax."""
    # Arrange
    cell_data = {
        "cell_id": "test_cell_1",
        "code": "print('Hello, World!'",
        "notebook_id": "test_notebook_1"
    }
    
    # Act
    result = validate_cell_data(cell_data)
    
    # Assert
    assert result["valid"] == False
    assert len(result["errors"]) > 0
    assert "SyntaxError" in str(result["errors"])