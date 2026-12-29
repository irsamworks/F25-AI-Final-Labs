from collections import deque

# ==========================================
# CAMPUS HELPDESK ASSISTANT
# Lab 7 - Integrated Revision of Labs 1-6
# ==========================================


# 1. CAMPUS SUPPORT GRAPH

campus_graph = {
    "Helpdesk": ["Administration", "Library"],
    "Administration": ["Registration Office", "Finance Office"],
    "Library": ["Library Office"],
    "Registration Office": ["Administration"],
    "Finance Office": ["Administration"],
    "Library Office": ["Library"]
}


# 2. PEAS DESCRIPTION

# Performance: Correct service identification and valid shortest route.
# Environment: University campus support system.
# Actuators: Display route and guidance message.
# Sensors: Student's text query.


# 3. NLP TEXT CLEANING AND TOKENIZATION

def clean_and_tokenize(text):
    text = text.lower()

    cleaned_text = ""

    for char in text:
        if char.isalnum() or char.isspace():
            cleaned_text += char

    tokens = cleaned_text.split()

    return tokens


# 4. KEYWORD-BASED SERVICE CLASSIFICATION

def identify_service(tokens):

    if any(word in tokens for word in
           ["registration", "admission", "enrollment"]):
        return "Registration Office"

    elif any(word in tokens for word in
             ["fee", "payment", "challan", "finance"]):
        return "Finance Office"

    elif any(word in tokens for word
             in ["book", "borrow", "library"]):
        return "Library Office"

    elif any(word in tokens for word
             in ["complaint", "issue", "helpdesk"]):
        return "Helpdesk"

    else:
        return None


# 5. BREADTH-FIRST SEARCH (BFS)

def bfs(graph, start, goal):

    queue = deque([[start]])

    visited = set()

    while queue:

        path = queue.popleft()

        node = path[-1]

        if node == goal:
            return path

        if node not in visited:

            visited.add(node)

            for neighbor in graph[node]:

                new_path = list(path)

                new_path.append(neighbor)

                queue.append(new_path)

    return None


# 6. MAIN CAMPUS HELPDESK ASSISTANT

def campus_helpdesk():

    print("\n====================================")
    print("     CAMPUS HELPDESK ASSISTANT")
    print("====================================")

    query = input("\nEnter your query: ")

    tokens = clean_and_tokenize(query)

    print("\nCleaned Tokens:", tokens)

    service = identify_service(tokens)

    if service is None:

        print("\nSorry! I could not identify your query.")

        print("Please contact the university helpdesk.")

        return

    print("\nIdentified Service:", service)

    print("\nSearching route using BFS...")

    route = bfs(campus_graph, "Helpdesk", service)

    if route:

        print("\nRoute:")

        print(" -> ".join(route))

        print("\nGuidance:")

        if service == "Registration Office":

            print("Please visit the Registration Office.")

        elif service == "Finance Office":

            print("Please visit the Finance Office for fee assistance.")

        elif service == "Library Office":

            print("Please visit the Library Office for book-related help.")

        elif service == "Helpdesk":

            print("Please contact the campus helpdesk.")

    print("\n====================================")
    print("Note: This is a basic AI demonstration.")
    print("Confirm official information with university staff.")
    print("====================================")


# 7. PROGRAM EXECUTION

if __name__ == "__main__":

    campus_helpdesk()