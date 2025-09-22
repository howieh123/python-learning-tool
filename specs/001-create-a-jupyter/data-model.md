# Data Model: Jupyter-Based Notebook Learning Tool

## Lesson

### Description
A structured learning module that contains explanations, examples, and exercises.

### Attributes
- id: Unique identifier for the lesson
- title: Descriptive title of the lesson
- content: Markdown content with explanations and examples
- difficulty_level: Beginner/Intermediate/Advanced
- estimated_time: Estimated time to complete the lesson (in minutes)
- prerequisites: List of lesson IDs that should be completed before this one

### Relationships
- Contains multiple Exercise entities
- Prerequisites reference other Lesson entities

## Exercise

### Description
A coding challenge that tests the user's understanding of a concept.

### Attributes
- id: Unique identifier for the exercise
- lesson_id: Reference to the parent Lesson
- description: Problem statement and instructions
- starter_code: Initial code template for the exercise
- solution: Reference solution for validation
- hints: List of hints to help users who are stuck
- validation_criteria: Rules for checking exercise completion

### Relationships
- Belongs to one Lesson entity
- Referenced by UserProgress for completion tracking

## UserProgress

### Description
Tracks which lessons a user has completed and their performance.

### Attributes
- user_id: Identifier for the user (could be local or system-based)
- lesson_id: Reference to the Lesson
- exercise_id: Reference to the Exercise (if tracking at exercise level)
- completed: Boolean indicating if the lesson/exercise is completed
- completion_date: Date when marked as completed
- attempts: Number of attempts made
- last_accessed: Timestamp of last interaction

### Relationships
- References Lesson and Exercise entities
- Associated with a user (local storage)

## NotebookCell

### Description
A unit of the notebook interface where users can write and execute code.

### Attributes
- id: Unique identifier for the cell
- notebook_id: Reference to the parent notebook
- cell_type: Code/Markdown/Raw
- content: The content of the cell (code or text)
- execution_count: Number of times executed
- output: Results from the last execution
- metadata: Additional information about the cell

### Relationships
- Part of a notebook structure
- Can reference other cells (for dependencies)