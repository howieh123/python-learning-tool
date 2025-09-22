import pytest
from src.utils.error_handler import format_error_for_beginners, handle_execution_error

def test_format_error_for_beginners_syntax_error():
    """Test formatting of SyntaxError for beginners."""
    # Arrange
    error = SyntaxError("invalid syntax")
    
    # Act
    result = format_error_for_beginners(error)
    
    # Assert
    assert result["type"] == "SyntaxError"
    assert result["message"] == "invalid syntax"
    assert "mistake in how you wrote your code" in result["beginner_friendly_explanation"]

def test_format_error_for_beginners_name_error():
    """Test formatting of NameError for beginners."""
    # Arrange
    error = NameError("name 'undefined_var' is not defined")
    
    # Act
    result = format_error_for_beginners(error)
    
    # Assert
    assert result["type"] == "NameError"
    assert result["message"] == "name 'undefined_var' is not defined"
    assert "variable or function that hasn't been defined yet" in result["beginner_friendly_explanation"]

def test_format_error_for_beginners_unknown_error():
    """Test formatting of unknown error types for beginners."""
    # Arrange
    class UnknownError(Exception):
        pass
    error = UnknownError("Something went wrong")
    
    # Act
    result = format_error_for_beginners(error)
    
    # Assert
    assert result["type"] == "UnknownError"
    assert result["message"] == "Something went wrong"
    assert "An error occurred in your code" in result["beginner_friendly_explanation"]

def test_handle_execution_error():
    """Test handling of execution errors."""
    # Arrange
    error = ValueError("Invalid value provided")
    
    # Act
    result = handle_execution_error(error)
    
    # Assert
    assert result["status"] == "error"
    assert "error" in result
    assert result["error"]["type"] == "ValueError"
    assert result["error"]["message"] == "Invalid value provided"