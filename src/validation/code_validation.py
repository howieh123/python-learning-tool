import ast
from typing import Dict, Any, List

def validate_code_syntax(code: str) -> Dict[str, Any]:
    """
    Validate Python code syntax.
    
    Args:
        code: Python code to validate
        
    Returns:
        Dictionary with validation results
    """
    try:
        ast.parse(code)
        return {
            "valid": True,
            "errors": []
        }
    except SyntaxError as e:
        return {
            "valid": False,
            "errors": [{
                "type": "SyntaxError",
                "message": str(e),
                "line": e.lineno,
                "column": e.offset
            }]
        }
    except Exception as e:
        return {
            "valid": False,
            "errors": [{
                "type": type(e).__name__,
                "message": str(e)
            }]
        }

def validate_cell_data(cell_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Validate cell data for execution.
    
    Args:
        cell_data: Dictionary containing cell data
        
    Returns:
        Dictionary with validation results
    """
    errors = []
    
    # Check required fields
    required_fields = ['cell_id', 'code', 'notebook_id']
    for field in required_fields:
        if field not in cell_data:
            errors.append(f"Missing required field: {field}")
    
    # Validate code syntax if present
    if 'code' in cell_data:
        syntax_result = validate_code_syntax(cell_data['code'])
        if not syntax_result['valid']:
            errors.extend(syntax_result['errors'])
    
    return {
        "valid": len(errors) == 0,
        "errors": errors
    }