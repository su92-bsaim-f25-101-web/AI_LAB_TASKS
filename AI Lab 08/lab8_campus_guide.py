from collections import deque
import re


campus_map = {
    "helpdesk": ["library", "registration", "finance"],
    "library": ["helpdesk", "it_desk"],
    "registration": ["helpdesk"],
    "finance": ["helpdesk", "it_desk"],
    "it_desk": ["library", "finance"],
}

services = {
    "library": {
        "node": "library",
        "keywords": ["library", "book", "books", "borrow", "reading", "catalog"],
        "message": "Library desk handles borrowing, returns, and study seating.",
    },
    "registration": {
        "node": "registration",
        "keywords": ["registration", "register", "office", "admission", "transcript", "schedule"],
        "message": "Registration Office handles enrollment, transcripts, and timetable requests.",
    },
    "finance": {
        "node": "finance",
        "keywords": ["fee", "fees", "challan", "payment", "scholarship", "finance"],
        "message": "Finance Desk assists with fee challans, dues, and scholarship checks.",
    },
    "it_desk": {
        "node": "it_desk",
        "keywords": ["it", "wifi", "account", "reset", "lms", "portal"],
        "message": "IT Desk helps with portal access, LMS sync, and campus network issues.",
    },
}


def tokenize(text):
    cleaned = re.sub(r"[^a-z0-9\s]", " ", text.lower())
    return cleaned.split()


def bfs_route(start, goal):
    if start == goal:
        return [start], [start]

    queue = deque([[start]])
    visited = {start}
    order = []

    while queue:
        path = queue.popleft()
        node = path[-1]
        order.append(node)

        for nxt in campus_map.get(node, []):
            if nxt == goal:
                order.append(nxt)
                return path + [nxt], order
            if nxt not in visited:
                visited.add(nxt)
                queue.append(path + [nxt])

    return None, order


def run_guide(query):
    tokens = tokenize(query)
    token_set = set(tokens)

    best_service = None
    best_score = 0

    for name, info in services.items():
        score = len(token_set.intersection(info["keywords"]))
        if score > best_score:
            best_score = score
            best_service = name

    print(f"Query: {query}")
    print(f"Tokens: {tokens}")

    if best_service is None:
        print("Service: unknown")
        print("Route: N/A")
        print("Reply: Query not recognized. Ask about library, registration, finance, or IT desk.")
        print("-" * 50)
        return

    info = services[best_service]
    route, order = bfs_route("helpdesk", info["node"])

    print(f"Service: {best_service} ({info['node']})")
    print(f"Visited (BFS): {' -> '.join(order)}")
    print(f"Route: {' -> '.join(route) if route else 'No path'}")
    print(f"Reply: {info['message']}")
    print("-" * 50)


if __name__ == "__main__":
    test_queries = [
        "I need help with the library",
        "Where is the registration office?",
        "Need to pay my fee challan and check scholarship",
        "How do I launch a rocket to Mars?",
    ]

    for q in test_queries:
        run_guide(q)
        