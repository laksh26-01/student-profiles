# Student profiles

A small Python program that stores student records in a dictionary and sorts them by roll number, name or marks.

## Run it

You need Python 3.

```
python student_profiles.py
```

## What it does

- Adds a student with a roll number, name, branch and marks
- Shows everyone sorted by roll number, name or marks (highest marks first)
- Finds one student by roll number

## How it works

Each roll number is a key in a dictionary. Its value is another dictionary with that student's details:

```python
students = {
    1: {"name": "Asha", "branch": "AIML", "marks": 88.0},
    2: {"name": "Ravi", "branch": "CSE", "marks": 75.0},
}
```

Finding a student is a direct lookup by key. Sorting uses Python's `sorted()` with a small function that tells it which detail to compare.

## Limits

Records are kept only while the program runs. Saving them to a file is the next step.
