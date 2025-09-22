# API Documentation

## Overview
This document describes the API endpoints for the Jupyter-based notebook learning tool.

## Endpoints

### Execute Code in Notebook Cell

**Endpoint**: `POST /api/cells/execute`

**Description**: Execute Python code in a notebook cell and return the results.

**Request Body**:
```json
{
  "cell_id": "string",
  "code": "string",
  "notebook_id": "string"
}
```

**Response**:
```json
{
  "cell_id": "string",
  "execution_count": "number",
  "output": "array",
  "status": "string"  // success, error
  "error": {
    "type": "string",
    "message": "string"
  }
}
```

**Error Responses**:
- 400: Invalid request format
- 404: Cell or notebook not found
- 500: Execution error

**Validation Rules**:
- Code must be valid Python syntax
- Cell must exist in the specified notebook
- User must have access to the notebook

### Save User Progress

**Endpoint**: `POST /api/progress/save`

**Description**: Save the user's progress in a lesson or exercise.

**Request Body**:
```json
{
  "user_id": "string",
  "lesson_id": "string",
  "exercise_id": "string",  // optional
  "completed": "boolean",
  "attempts": "number"
}
```

**Response**:
```json
{
  "status": "string",  // success, error
  "message": "string"
}
```

**Error Responses**:
- 400: Invalid request format
- 404: Lesson or exercise not found
- 500: Storage error

**Validation Rules**:
- Lesson must exist
- Exercise must exist if specified
- User must be authenticated