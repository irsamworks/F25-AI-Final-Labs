from collections import deque
import string

# ==========================================
# LAB 8: STUDENT CAMPUS GUIDE
# ==========================================

# PEAS Specification:
# Performance: Correct service identification and valid routes.
# Environment: University campus.
# Actuators: Display service, route, and helpful response.
# Sensors: Student's text query entered through keyboard.

# 1. Campus Services and Keyword Mapping

services = {
    "Registration Office": {
        "keywords": ["registration", "admission", "enrollment"],
        "response": "You can visit the Registration Office for admission and enrollment assistance."
    },

    "Finance Office": {
        "keywords": ["fee", "payment", "challan"],
        "response": "You can visit the Finance Office for fee and payment-related assistance."
    },

    "Library Office": {
        "keywords": ["library", "books", "borrow"],
        "response": "You can visit the Library Office for books and library-related assistance."
    },

    "Examination Office": {
        "keywords": ["exam", "examination", "result"],
        "response": "You can visit the Examination Office for examination and result-related assistance."
    }
}


# 2. Campus Graph

campus_graph = {
    "Helpdesk": ["Administration", "Library"],
    "Administration": [
        "Helpdesk",
        "Registration Office",
        "Finance Office",
        "Examination Office"
    ],
    "Library": ["Helpdesk", "Library Office"],
    "Registration Office": ["Administration"],
    "Finance Office": ["Administration"],
    "Examination Office": ["Administration"],
    "Library Office": ["Library"]
}


# 3. NLP: Text Cleaning and Tokenization

def clean_and_tokenize(text):
    text = text.lower()

    for punctuation in string.punctuation:
        text = text.replace(punctuation, "")

    tokens = text.split()

    return tokens


# 4. Rule-Based Service Identification

def identify_service(tokens):

    for service, details in services.items():

        for keyword in details["keywords"]:

            if keyword in tokens:
                return service

    return None


# 5. BFS Search Algorithm

def bfs(graph, start, goal):

    queue = deque([[start]])
    visited = set()

    while queue:

        path = queue.popleft()
        current_node = path[-1]

        if current_node == goal:
            return path

        if current_node not in visited:
            visited.add(current_node)

            for neighbor in graph[current_node]:
                if neighbor not in visited:
                    new_path = path + [neighbor]
                    queue.append(new_path)

    return None


# 6. Main Campus Guide Program

def student_campus_guide():

    print("\n===================================")
    print("       STUDENT CAMPUS GUIDE")
    print("===================================")

    query = input("\nEnter your question: ")

    # NLP Processing
    tokens = clean_and_tokenize(query)

    print("\nProcessed Tokens:", tokens)

    # Identify Service
    selected_service = identify_service(tokens)

    if selected_service is not None:

        print("\nSelected Service:", selected_service)

        # Find Route Using BFS
        route = bfs(
            campus_graph,
            "Helpdesk",
            selected_service
        )

        if route:
            print("\nRoute to Service:")
            print(" -> ".join(route))

            print("\nResponse:")
            print(services[selected_service]["response"])

        else:
            print("\nNo route found to this service.")

    else:

        print("\nSorry! I could not understand your query.")
        print("Please contact the university Helpdesk for assistance.")

    print("\n===================================")
    print("Thank you for using Campus Guide!")
    print("===================================")


# 7. Run the Program

if __name__ == "__main__":
    student_campus_guide()