from typing import Dict, Any

def format_error_for_beginners(error: Exception) -> Dict[str, Any]:
    """
    Format error messages in a beginner-friendly way.
    
    Args:
        error: Exception to format
        
    Returns:
        Dictionary with beginner-friendly error information
    """
    error_type = type(error).__name__
    error_message = str(error)
    
    # Provide beginner-friendly explanations
    beginner_explanations = {
        "SyntaxError": "There's a mistake in how you wrote your code. Check for missing quotes, parentheses, or colons.",
        "NameError": "You're trying to use a variable or function that hasn't been defined yet.",
        "IndentationError": "Python is very picky about spaces and tabs. Make sure your code is indented correctly.",
        "TypeError": "You're trying to do something with the wrong type of data (like adding text to a number).",
        "ValueError": "The function received the right type of data, but with an inappropriate value.",
        "IndexError": "You're trying to access a position in a list that doesn't exist.",
        "KeyError": "You're trying to access a dictionary key that doesn't exist."
    }
    
    explanation = beginner_explanations.get(error_type, "An error occurred in your code.")
    
    return {
        "type": error_type,
        "message": error_message,
        "beginner_friendly_explanation": explanation
    }

def handle_execution_error(error: Exception) -> Dict[str, Any]:
    """
    Handle execution errors and format them appropriately.
    
    Args:
        error: Exception that occurred during execution
        
    Returns:
        Dictionary with error information
    """
    formatted_error = format_error_for_beginners(error)
    
    return {
        "status": "error",
        "error": formatted_error
    }