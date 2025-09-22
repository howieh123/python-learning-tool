import logging
from datetime import datetime
from typing import Dict, Any

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('jupyter_learning_tool.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger('jupyter_learning_tool')

def log_request_response(request: Dict[str, Any], response: Dict[str, Any]):
    """
    Log API requests and responses.
    
    Args:
        request: Request data
        response: Response data
    """
    logger.info(f"Request: {request}")
    logger.info(f"Response: {response}")

def log_execution_start(cell_id: str, code: str):
    """
    Log the start of code execution.
    
    Args:
        cell_id: ID of the cell being executed
        code: Code being executed
    """
    logger.info(f"Starting execution of cell {cell_id}")
    logger.debug(f"Code: {code[:100]}...")  # Log first 100 characters of code

def log_execution_result(cell_id: str, result: Dict[str, Any]):
    """
    Log the result of code execution.
    
    Args:
        cell_id: ID of the cell that was executed
        result: Execution result
    """
    if result.get('status') == 'success':
        logger.info(f"Execution of cell {cell_id} completed successfully")
    else:
        logger.error(f"Execution of cell {cell_id} failed: {result.get('error')}")

def log_progress_save(user_id: str, lesson_id: str, exercise_id: Optional[str] = None):
    """
    Log progress saving.
    
    Args:
        user_id: ID of the user
        lesson_id: ID of the lesson
        exercise_id: ID of the exercise (optional)
    """
    if exercise_id:
        logger.info(f"Saving progress for user {user_id}, lesson {lesson_id}, exercise {exercise_id}")
    else:
        logger.info(f"Saving progress for user {user_id}, lesson {lesson_id}")