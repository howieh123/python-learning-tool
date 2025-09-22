# Contract: Save User Progress

## Endpoint
POST /api/progress/save

## Description
Save the user's progress in a lesson or exercise.

## Request
```json
{
  "user_id": "string",
  "lesson_id": "string",
  "exercise_id": "string",  // optional
  "completed": "boolean",
  "attempts": "number"
}
```

## Response
```json
{
  "status": "string",  // success, error
  "message": "string"
}
```

## Error Responses
- 400: Invalid request format
- 404: Lesson or exercise not found
- 500: Storage error

## Validation Rules
- Lesson must exist
- Exercise must exist if specified
- User must be authenticated