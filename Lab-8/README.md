# Lab 8: Mid-Term Preparation – Integrated Practical

## Student Campus Guide

**Course:** CAI601400 — Artificial Intelligence Lab  
**Week:** 8  
**Focus:** Mid-Term Preparation  
**CLO:** CLO1–CLO3  

## 1. Project Description

The Student Campus Guide is a simple Python-based AI application that helps students identify university services and find routes to their respective offices.

The program accepts a student query, processes the text using basic Natural Language Processing (NLP), identifies the requested service through keyword matching, and uses Breadth-First Search (BFS) to find a route from the Helpdesk.

If the query is not recognized, the program displays a fallback message.

## 2. Technologies Used

- Python 3
- Dictionaries
- Functions
- Lists and Sets
- Graph Representation
- Breadth-First Search (BFS)
- Basic Natural Language Processing
- `collections.deque`
- `string` module

## 3. Main Features

- Accepts student queries through the terminal.
- Converts text into lowercase.
- Removes punctuation.
- Tokenizes input text.
- Identifies campus services using keyword rules.
- Represents campus locations using a graph.
- Finds routes using BFS.
- Provides helpful responses.
- Handles unknown queries without crashing.

## 4. Supported Campus Services

| Service | Keywords |
|---|---|
| Registration Office | registration, admission, enrollment |
| Finance Office | fee, payment, challan |
| Library Office | library, books, borrow |
| Examination Office | exam, examination, result |

## 5. Campus Graph

The campus graph contains seven locations:

- Helpdesk
- Administration
- Library
- Registration Office
- Finance Office
- Examination Office
- Library Office

The program uses BFS to find a route from the Helpdesk to the selected service.

## 6. Project Structure

```text
Lab-8/
│
├── student_campus_guide.py
├── Lab8_Report.docx
├── README.md
│
└── outputs/
    ├── registration_test.png
    ├── finance_test.png
    ├── library_test.png
    └── unknown_query_test.png
```

## 7. How to Run

Make sure Python 3 is installed.

Open the terminal in the repository's root directory and execute:

```bash
python Lab-8/student_campus_guide.py
```

Enter a student query when prompted.

## 8. Testing

The program was tested with four different queries.

| Test | Query | Expected Result |
|---|---|---|
| 1 | Where can I get help with registration? | Registration Office |
| 2 | Where can I pay my university fee? | Finance Office |
| 3 | I need help with the library. | Library Office |
| 4 | What is the weather today? | Unknown query fallback |

All four tests passed successfully.

## 9. AI Concepts Used

- **AI Fundamentals:** Rule-based decision-making.
- **Intelligent Agents:** PEAS specification.
- **Search Algorithms:** Graph representation and BFS.
- **Natural Language Processing:** Text normalization and tokenization.
- **Knowledge Representation:** Dictionaries and graph structures.

Other concepts from Labs 1–7, including A*, Minimax, Alpha-Beta pruning and embeddings, are revision topics and are not implemented in this program.

## 10. Limitations

- The program recognizes only predefined keywords.
- It does not understand every possible student query.
- The campus graph is simplified.
- It does not access live university information.
- Its responses should not be treated as official university instructions.

## 11. Conclusion

This practical integrates basic AI concepts, intelligent agents, PEAS, graph search, BFS, NLP and rule-based decision-making.

It provides a small working example of a university information assistant and supports revision for the mid-term examination.