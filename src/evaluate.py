from search import bm25_search, vector_search, hybrid_search, hybrid_rerank

# (question, text that must appear in a correct chunk)
QUESTIONS = [
    # exact codes (BM25 should do well)
    ("POL-204", "POL-204"),
    ("What does IT-501 say?", "IT-501"),
    ("SAF-601", "SAF-601"),
    ("CON-702", "CON-702"),
    # meaning-based (vector should do well)
    ("How many days can I work remotely each week?", "POL-205"),
    ("How long is the notice period when resigning?", "POL-404"),
    ("What should I do if my laptop is stolen?", "IT-504"),
    ("How often are employee performance reviews held?", "POL-402"),
    ("How much food money do I get on business trips?", "POL-303"),
    ("Who is the manager of the Finance department?", "Department: Finance, Manager"),
]

METHODS = [
    ("BM25", bm25_search),
    ("Vector", vector_search),
    ("Hybrid", hybrid_search),
    ("Hybrid + rerank", hybrid_rerank),
]


def is_hit(results, expected):
    return any(expected in c["text"] for c in results[:3])


def main():
    scores = {name: 0 for name, _ in METHODS}

    for question, expected in QUESTIONS:
        marks = []
        for name, fn in METHODS:
            ok = is_hit(fn(question), expected)
            scores[name] += int(ok)
            marks.append(f"{name}:{'Y' if ok else 'N'}")
        print(question[:45].ljust(47), " ".join(marks))

    total = len(QUESTIONS)
    print()
    print("Hit rate @3: " + " | ".join(f"{n} {scores[n]}/{total}" for n, _ in METHODS))


if __name__ == "__main__":
    main()