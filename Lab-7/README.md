# Lab 7: Integrated Revision of Labs 1–6

## Project Title
Campus Helpdesk Assistant

## Description
A simple rule-based AI application that helps university students identify campus support services through natural language queries.

The application uses NLP text cleaning, tokenization, keyword matching, graph representation and Breadth-First Search (BFS) to identify services and generate suitable routes.

## Technologies Used
- Python 3
- Collections module
- Breadth-First Search
- Natural Language Processing
- Rule-Based Classification

## Features
1. Accepts student queries.
2. Cleans and tokenizes input text.
3. Identifies services using keyword matching.
4. Represents campus locations using a graph.
5. Finds routes using BFS.
6. Provides relevant guidance.
7. Handles unknown queries with a fallback response.

## Supported Services
- Registration Office
- Finance Office
- Library Office
- Helpdesk

## How to Run

1. Open the project folder in VS Code.
2. Open the terminal.
3. Execute:

```bash
python Lab-7/campus_helpdesk.py
```

4. Enter a student query.

## Testing
The application was tested with four queries:
- Registration assistance
- University fee payment
- Library assistance
- Unknown query

All four test cases produced the expected results.

## Limitations
This is a basic educational demonstration. It uses predefined keywords and a fixed campus graph. It does not provide authoritative university information.

## Author
Irsam Fatima