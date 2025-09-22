# Contract: Execute Code in Notebook Cell

## Endpoint
POST /api/cells/execute

## Description
Execute Python code in a notebook cell and return the results.

## Request
```json
{
  "cell_id": "string",
  "code": "string",
  "notebook_id": "string"
}
```

## Response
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

## Error Responses
- 400: Invalid request format
- 404: Cell or notebook not found
- 500: Execution error

## Validation Rules
- Code must be valid Python syntax
- Cell must exist in the specified notebook
- User must have access to the notebook