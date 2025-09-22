#!/usr/bin/env python3
"""
Create the first lesson in the Python Learning Tool.
"""

import sys
import os
from datetime import datetime

# Add src to path so we can import our modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.models.lesson import Lesson
from src.models.exercise import Exercise
from src.services.lesson_service import LessonService
from src.services.exercise_service import ExerciseService

def create_first_lesson():
    """Create the first lesson on Python variables and data types."""
    
    # Initialize services
    lesson_service = LessonService()
    exercise_service = ExerciseService()
    
    # Create the lesson
    lesson = Lesson(
        id="lesson_1_variables",
        title="Python Variables and Data Types",
        content="""# Lesson 1: Python Variables and Data Types

## Welcome to Python Programming!

In this lesson, you'll learn about one of the most fundamental concepts in programming: **variables**. Variables are like containers that store information that your program can use.

### What you'll learn:
- What are variables and why we use them
- How to create and use variables in Python
- Different types of data that variables can store
- Best practices for naming variables

### Estimated time: 20-30 minutes

Let's get started!

## What are Variables?

Think of variables like labeled boxes where you can store information. Just like you might have a box labeled "toys" to store your toys, in programming we create variables with names to store different kinds of information.

In Python, creating a variable is simple. You just give it a name and assign it a value using the equals sign (`=`).

## Data Types in Python

Variables can store different types of information. The most common types you'll use are:

1. **Strings** (`str`) - Text information, surrounded by quotes
2. **Integers** (`int`) - Whole numbers, positive or negative
3. **Floats** (`float`) - Decimal numbers
4. **Booleans** (`bool`) - True or False values

## Variable Naming Rules

When naming variables in Python, there are some rules to follow:

✅ **Good variable names:**
- Use descriptive names (like `student_name` instead of `x`)
- Can contain letters, numbers, and underscores
- Must start with a letter or underscore
- Use lowercase letters (this is a Python convention)

❌ **Bad variable names:**
- Can't start with a number
- Can't contain spaces or special characters (except underscore)
- Can't be Python keywords (like `print`, `if`, `for`, etc.)

## Changing Variable Values

Variables can be changed after they're created. This is one of the reasons they're called "variables" - their values can vary!""",
        difficulty_level="Beginner",
        estimated_time=30,  # minutes
        prerequisites=[],
        exercise_ids=["ex1_variables", "ex2_datatypes", "ex3_naming", "ex4_score"]
    )
    
    # Save the lesson
    created_lesson = lesson_service.create_lesson(lesson)
    print(f"✓ Created lesson: {created_lesson.title}")
    
    # Create exercises
    exercises = [
        Exercise(
            id="ex1_variables",
            lesson_id="lesson_1_variables",
            description="Create Your Own Variables - Create two variables: `my_name` (string) and `my_age` (integer), then print them.",
            starter_code="# Create your variables here:\n\n\n# Print your variables here:",
            solution='my_name = "Alice"\nmy_age = 12\nprint("My name is:", my_name)\nprint("My age is:", my_age)',
            hints=[
                "Use the assignment operator (=) to create variables",
                "Text values need to be in quotes",
                "Use the print() function to display your variables"
            ],
            validation_criteria=[
                "Variable my_name exists and is a string",
                "Variable my_age exists and is an integer",
                "Both variables are printed"
            ]
        ),
        Exercise(
            id="ex2_datatypes",
            lesson_id="lesson_1_variables",
            description="Identify Data Types - Create one variable for each data type (string, integer, float, boolean) and print them.",
            starter_code="# Create your variables here:\n\n\n# Print your variables here:",
            solution='favorite_color = "blue"\nnumber_of_pets = 2\nprice = 19.99\nis_sunny = True\nprint(favorite_color, number_of_pets, price, is_sunny)',
            hints=[
                "Remember strings need quotes around them",
                "Integers are whole numbers without quotes",
                "Floats are decimal numbers",
                "Booleans are just True or False (no quotes)"
            ],
            validation_criteria=[
                "Four variables created with different data types",
                "All variables are printed"
            ]
        ),
        Exercise(
            id="ex3_naming",
            lesson_id="lesson_1_variables",
            description="Fix the Variable Names - Correct the variable names that don't follow Python's naming rules.",
            starter_code="# Fix these variable names:\n1st_place = \"Alice\"        # ❌ Can't start with a number\nuser score = 95           # ❌ Can't contain spaces\nis-it-finished = False    # ❌ Can't contain hyphens\n\n# Print the fixed variables:\nprint(1st_place, user score, is-it-finished)  # This will also need fixing",
            solution='first_place = "Alice"\nuser_score = 95\nis_finished = False\nprint(first_place, user_score, is_finished)',
            hints=[
                "Variable names can't start with numbers - try adding a word first",
                "Replace spaces with underscores",
                "Replace hyphens with underscores",
                "Make sure to update the print statement too"
            ],
            validation_criteria=[
                "All variable names follow Python naming rules",
                "Variables are printed correctly"
            ]
        ),
        Exercise(
            id="ex4_score",
            lesson_id="lesson_1_variables",
            description="Track a Game Score - Create a score variable, modify it with operations, and print the final result.",
            starter_code="# Create and update your score variable here:",
            solution='score = 0\nscore = score + 50\nscore = score - 10\nscore = score * 2\nprint("Final score:", score)',
            hints=[
                "Start with score = 0",
                "Use + to add points",
                "Use - to subtract points",
                "Use * to multiply",
                "Print the final result"
            ],
            validation_criteria=[
                "Variable score is created and modified correctly",
                "Mathematical operations are performed",
                "Final score is printed"
            ]
        )
    ]
    
    # Save the exercises
    for exercise in exercises:
        created_exercise = exercise_service.create_exercise(exercise)
        print(f"✓ Created exercise: {created_exercise.description[:50]}...")
    
    print("\n🎉 First lesson created successfully!")
    print("You can now explore the lesson in the notebook: lesson_1_variables.ipynb")

if __name__ == "__main__":
    create_first_lesson()