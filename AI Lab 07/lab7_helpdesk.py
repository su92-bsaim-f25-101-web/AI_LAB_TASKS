from collections import deque
import re


graph = {
    "helpdesk": ["registrar", "library", "finance"],
    "registrar": ["helpdesk", "admissions"],
    "library": ["helpdesk", "it_support"],
    "finance": ["helpdesk", "scholarships"],
    "admissions": ["registrar"],
    "it_support": ["library"],
    "scholarships": ["finance"],
}

rules = {
    "registration": (
        "registrar",
        "Check with the Registrar Office for course registration and enrollment.",
    ),
    "library": (
        "library",
        "Go to the Library for books, borrowing, and study space.",
    ),
    "it": (
        "it_support",
        "Contact IT Support for Wi-Fi, portal login, or email issues.",
    ),
    "fees": (
        "scholarships",
        "Ask Finance/Scholarships about fee challans, dues, or financial aid.",
    ),
}

keywords = {
    "registration": ["register", "registration", "enroll", "course", "add", "drop"],
    "library": ["library", "book", "books", "borrow", "return", "study"],
    "it": ["wifi", "wi-fi", "portal", "login", "password", "email", "laptop"],
    "fees": ["fee", "fees", "scholarship", "grant", "aid", "tuition"],
}


def tokenize_query(text):
    text = re.sub(r"[^a-z0-9\s-]", " ", text.lower())
    return text.split()


def detect_service(tokens):
    token_set = set(tokens)
    best_service = None
    best_hits = 0

    for service, words in keywords.items():
        hits = len(token_set.intersection(words))
        if hits > best_hits:
            best_hits = hits
            best_service = service

    return best_service


def find_path_bfs(start, goal):
    queue = deque([[start]])
    visited = {start}
    visited_order = []

    while queue:
        path = queue.popleft()
        current = path[-1]
        visited_order.append(current)

        if current == goal:
            return path, visited_order

        for nxt in graph.get(current, []):
            if nxt not in visited:
                visited.add(nxt)
                queue.append(path + [nxt])

    return None, visited_order


def run_helpdesk(query):
    tokens = tokenize_query(query)
    service = detect_service(tokens)

    print(f"Query: {query}")
    print(f"Tokens: {tokens}")

    if service is None:
        print("Service: unknown")
        print("Route: N/A")
        print("Reply: Topic not recognized. Please visit the main helpdesk (general guidance only).")
        print("-" * 50)
        return

    target_node, reply = rules[service]
    path, visited_order = find_path_bfs("helpdesk", target_node)

    print(f"Service: {service} ({target_node})")
    print(f"Visited (BFS): {' -> '.join(visited_order)}")
    print(f"Route: {' -> '.join(path) if path else 'No path found'}")
    print(f"Reply: {reply} (Verify official policy with staff.)")
    print("-" * 50)


if __name__ == "__main__":
    queries = [
        "Where can I get help with registration?",
        "My portal login and wifi are not working",
        "Can I borrow books from the library?",
        "What is tomorrow's canteen discount?",
    ]

    for q in queries:
        run_helpdesk(q)
