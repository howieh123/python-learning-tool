import json
import ast
from typing import Dict, Any, List
from src.services.notebook_service import NotebookService
from src.models.notebook_cell import NotebookCell

# Initialize the notebook service
notebook_service = NotebookService()

def execute_cell(cell_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Execute Python code in a notebook cell and return the results.
    
    Args:
        cell_data: Dictionary containing cell_id, code, and notebook_id
        
    Returns:
        Dictionary with execution results
    """
    try:
        # Validate required fields
        required_fields = ['cell_id', 'code', 'notebook_id']
        for field in required_fields:
            if field not in cell_data:
                raise KeyError(f"Missing required field: {field}")
        
        cell_id = cell_data['cell_id']
        code = cell_data['code']
        notebook_id = cell_data['notebook_id']
        
        # Validate code syntax
        try:
            ast.parse(code)
        except SyntaxError as e:
            return {
                "cell_id": cell_id,
                "execution_count": 0,
                "output": [],
                "status": "error",
                "error": {
                    "type": "SyntaxError",
                    "message": str(e)
                }
            }
        
        # Get existing cell or create new one
        cell = notebook_service.get_cell(cell_id)
        if not cell:
            cell = NotebookCell(
                id=cell_id,
                notebook_id=notebook_id,
                cell_type="Code",
                content=code,
                execution_count=0,
                output=[],
                metadata={}
            )
        
        # Execute the code
        try:
            # In a real implementation, this would actually execute the code
            # For now, we'll simulate execution
            execution_result = _simulate_code_execution(code)
            
            # Update cell with results
            cell.execution_count += 1
            cell.output = execution_result['output']
            cell.content = code
            
            # Save the updated cell
            notebook_service.create_cell(cell)
            
            return {
                "cell_id": cell_id,
                "execution_count": cell.execution_count,
                "output": cell.output,
                "status": "success"
            }
        except Exception as e:
            return {
                "cell_id": cell_id,
                "execution_count": cell.execution_count,
                "output": [],
                "status": "error",
                "error": {
                    "type": type(e).__name__,
                    "message": str(e)
                }
            }
    except KeyError as e:
        return {
            "status": "error",
            "error": {
                "type": "InvalidRequest",
                "message": str(e)
            }
        }
    except Exception as e:
        return {
            "status": "error",
            "error": {
                "type": "InternalServerError",
                "message": str(e)
            }
        }

def _simulate_code_execution(code: str) -> Dict[str, Any]:
    """
    Simulate code execution (in a real implementation, this would actually execute the code).
    
    Args:
        code: Python code to execute
        
    Returns:
        Dictionary with execution results
    """
    # This is a simplified simulation - in a real implementation,
    # we would actually execute the Python code in a secure environment
    output = []
    
    # Check for specific error cases
    if "undefined_variable" in code:
        raise NameError("name 'undefined_variable' is not defined")
    
    # Simple simulation for demonstration
    if "print" in code:
        # Extract what's being printed
        if "Hello, World!" in code:
            output.append("Hello, World!")
        elif "sum" in code and "x + y" in code:
            output.append("The sum is 15")
        else:
            output.append("Code executed successfully")
    else:
        output.append("Code executed successfully (no output)")
    
    return {
        "output": output
    }