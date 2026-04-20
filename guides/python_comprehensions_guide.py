"""
================================================================================
  PYTHON COMPREHENSIONS — A COMPREHENSIVE GUIDE
  Covers: List, Dict, Set, Generator Comprehensions
  Topics: Conditionals, Nested, Real-World Use Cases
================================================================================
"""

# ──────────────────────────────────────────────────────────────────────────────
# 1. LIST COMPREHENSIONS — BASICS
# ──────────────────────────────────────────────────────────────────────────────

# Syntax: [expression for item in iterable]

# Traditional loop
squares_loop = []
for x in range(10):
    squares_loop.append(x ** 2)

# List comprehension equivalent
squares = [x ** 2 for x in range(10)]
print("Squares:", squares)
# [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]

# String transformation
words = ["hello", "world", "python"]
uppercased = [word.upper() for word in words]
print("Uppercased:", uppercased)
# ['HELLO', 'WORLD', 'PYTHON']

# Applying a function to each element
import math
nums = [1, 4, 9, 16, 25]
roots = [math.sqrt(n) for n in nums]
print("Square roots:", roots)
# [1.0, 2.0, 3.0, 4.0, 5.0]


# ──────────────────────────────────────────────────────────────────────────────
# 2. LIST COMPREHENSIONS — WITH CONDITIONALS
# ──────────────────────────────────────────────────────────────────────────────

# --- 2a. Filtering (if at the END) ---
# Syntax: [expression for item in iterable if condition]

evens = [x for x in range(20) if x % 2 == 0]
print("Evens:", evens)
# [0, 2, 4, 6, 8, 10, 12, 14, 16, 18]

long_words = [w for w in ["cat", "elephant", "dog", "rhinoceros"] if len(w) > 4]
print("Long words:", long_words)
# ['elephant', 'rhinoceros']

# Filter out None values
raw = [1, None, 3, None, 5]
cleaned = [x for x in raw if x is not None]
print("Cleaned:", cleaned)
# [1, 3, 5]

# --- 2b. Conditional Expression / Ternary (if-else in the EXPRESSION) ---
# Syntax: [value_if_true if condition else value_if_false for item in iterable]

labels = ["even" if x % 2 == 0 else "odd" for x in range(6)]
print("Labels:", labels)
# ['even', 'odd', 'even', 'odd', 'even', 'odd']

# Clamp negative numbers to 0
values = [-3, 7, -1, 0, 5, -9]
clamped = [x if x >= 0 else 0 for x in values]
print("Clamped:", clamped)
# [0, 7, 0, 0, 5, 0]

# --- 2c. Multiple conditions ---
# Numbers divisible by both 3 and 5
fizzbuzz = [x for x in range(1, 51) if x % 3 == 0 and x % 5 == 0]
print("FizzBuzz numbers:", fizzbuzz)
# [15, 30, 45]


# ──────────────────────────────────────────────────────────────────────────────
# 3. NESTED LIST COMPREHENSIONS
# ──────────────────────────────────────────────────────────────────────────────

# --- 3a. Flattening a 2D list ---
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flat = [num for row in matrix for num in row]
print("Flattened:", flat)
# [1, 2, 3, 4, 5, 6, 7, 8, 9]

# --- 3b. Building a 2D matrix ---
grid = [[row * col for col in range(1, 4)] for row in range(1, 4)]
print("Grid:")
for row in grid:
    print(" ", row)
# [1, 2, 3]
# [2, 4, 6]
# [3, 6, 9]

# --- 3c. Transposing a matrix ---
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
transposed = [[row[i] for row in matrix] for i in range(3)]
print("Transposed:")
for row in transposed:
    print(" ", row)
# [1, 4, 7]
# [2, 5, 8]
# [3, 6, 9]

# --- 3d. Cartesian product (all pairs) ---
colors = ["red", "green"]
sizes  = ["S", "M", "L"]
combos = [(c, s) for c in colors for s in sizes]
print("Combos:", combos)
# [('red','S'),('red','M'),('red','L'),('green','S'),('green','M'),('green','L')]

# --- 3e. Nested with condition (upper-triangle of pairs) ---
pairs = [(i, j) for i in range(4) for j in range(4) if i < j]
print("Upper-triangle pairs:", pairs)
# [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]


# ──────────────────────────────────────────────────────────────────────────────
# 4. DICTIONARY COMPREHENSIONS
# ──────────────────────────────────────────────────────────────────────────────

# Syntax: {key_expr: value_expr for item in iterable}

# --- 4a. Basic ---
word_lengths = {word: len(word) for word in ["apple", "banana", "cherry"]}
print("Word lengths:", word_lengths)
# {'apple': 5, 'banana': 6, 'cherry': 6}

# --- 4b. Inverting a dictionary ---
original = {"a": 1, "b": 2, "c": 3}
inverted = {v: k for k, v in original.items()}
print("Inverted:", inverted)
# {1: 'a', 2: 'b', 3: 'c'}

# --- 4c. With a filter ---
scores = {"Alice": 88, "Bob": 45, "Carol": 92, "Dave": 60}
passed = {name: score for name, score in scores.items() if score >= 60}
print("Passed:", passed)
# {'Alice': 88, 'Carol': 92, 'Dave': 60}

# --- 4d. Transforming keys and values ---
prices_usd = {"apple": 1.2, "banana": 0.5, "cherry": 2.0}
EUR_RATE = 0.92
prices_eur = {item: round(price * EUR_RATE, 2) for item, price in prices_usd.items()}
print("Prices in EUR:", prices_eur)
# {'apple': 1.1, 'banana': 0.46, 'cherry': 1.84}

# --- 4e. Grouping by first letter ---
words = ["apple", "avocado", "banana", "blueberry", "cherry"]
grouped = {
    letter: [w for w in words if w.startswith(letter)]
    for letter in set(w[0] for w in words)
}
print("Grouped:", grouped)
# {'a': ['apple', 'avocado'], 'b': ['banana', 'blueberry'], 'c': ['cherry']}


# ──────────────────────────────────────────────────────────────────────────────
# 5. SET COMPREHENSIONS
# ──────────────────────────────────────────────────────────────────────────────

# Syntax: {expression for item in iterable}
# Result is always deduplicated (a set)

# --- 5a. Basic ---
unique_lengths = {len(w) for w in ["cat", "dog", "elephant", "ant", "lion"]}
print("Unique lengths:", unique_lengths)
# {3, 8, 4}  (order may vary)

# --- 5b. Unique first characters ---
words = ["apple", "avocado", "banana", "blueberry", "cherry"]
first_chars = {w[0] for w in words}
print("First chars:", first_chars)
# {'a', 'b', 'c'}

# --- 5c. Common elements between two lists (without using & operator) ---
list_a = [1, 2, 3, 4, 5, 2, 3]
list_b = [3, 4, 5, 6, 7, 3, 4]
common = {x for x in list_a if x in list_b}
print("Common:", common)
# {3, 4, 5}


# ──────────────────────────────────────────────────────────────────────────────
# 6. GENERATOR EXPRESSIONS
# ──────────────────────────────────────────────────────────────────────────────

# Syntax: (expression for item in iterable)
# Lazy evaluation — computes one item at a time, memory-efficient

# --- 6a. Basic generator ---
gen = (x ** 2 for x in range(10))
print("Generator object:", gen)
print("First value:", next(gen))   # 0
print("Second value:", next(gen))  # 1

# --- 6b. Consuming with sum/max/min (no list needed) ---
total = sum(x ** 2 for x in range(1_000_000))   # memory-efficient!
print("Sum of squares (0..999999):", total)

# --- 6c. Passing to a function directly (single-argument shorthand) ---
words = ["hello", "world", "python", "rocks"]
longest = max(len(w) for w in words)
print("Longest word length:", longest)
# 6

# --- 6d. any() / all() with generators (short-circuits!) ---
numbers = [2, 4, 6, 8, 11, 12]
has_odd    = any(x % 2 != 0 for x in numbers)
all_even   = all(x % 2 == 0 for x in numbers)
print("Has odd:", has_odd)      # True
print("All even:", all_even)    # False


# ──────────────────────────────────────────────────────────────────────────────
# 7. REAL-WORLD USE CASES
# ──────────────────────────────────────────────────────────────────────────────

# ── 7a. DATA CLEANING ──────────────────────────────────────────────────────

raw_records = [
    {"name": "  Alice ", "age": "30", "score": "88.5"},
    {"name": "BOB",      "age": "25", "score": "72.0"},
    {"name": "carol",    "age": "28", "score": "91.3"},
]

cleaned = [
    {
        "name":  rec["name"].strip().title(),
        "age":   int(rec["age"]),
        "score": float(rec["score"]),
    }
    for rec in raw_records
]
print("\nCleaned records:")
for r in cleaned:
    print(" ", r)


# ── 7b. TEXT PREPROCESSING (NLP) ──────────────────────────────────────────

import re

STOPWORDS = {"the", "a", "is", "in", "it", "of", "and", "to", "was"}

def preprocess(text: str) -> list[str]:
    tokens = re.findall(r"\b[a-zA-Z]+\b", text.lower())
    return [t for t in tokens if t not in STOPWORDS and len(t) > 2]

corpus = [
    "The quick brown fox jumps over the lazy dog.",
    "Python is a versatile and powerful language.",
    "It was the best of times, it was the worst of times.",
]

processed_corpus = [preprocess(doc) for doc in corpus]
print("\nProcessed corpus:")
for doc in processed_corpus:
    print(" ", doc)

# Vocabulary (all unique tokens across corpus)
vocabulary = {token for doc in processed_corpus for token in doc}
print("Vocabulary size:", len(vocabulary))


# ── 7c. MATRIX OPERATIONS ─────────────────────────────────────────────────

def matrix_multiply(A, B):
    """Pure-comprehension matrix multiplication."""
    cols_B = list(zip(*B))   # transpose B for easy column access
    return [
        [sum(a * b for a, b in zip(row, col)) for col in cols_B]
        for row in A
    ]

A = [[1, 2], [3, 4]]
B = [[5, 6], [7, 8]]
C = matrix_multiply(A, B)
print("\nMatrix A × B:")
for row in C:
    print(" ", row)
# [19, 22]
# [43, 50]


# ── 7d. FILE PARSING ───────────────────────────────────────────────────────

# Simulate CSV lines (header + data)
csv_lines = [
    "name,department,salary",
    "Alice,Engineering,95000",
    "Bob,Marketing,72000",
    "Carol,Engineering,105000",
    "Dave,Marketing,68000",
    "Eve,Engineering,88000",
]

header, *rows = csv_lines
columns = header.split(",")

employees = [
    dict(zip(columns, row.split(",")))
    for row in rows
]

# Convert salary to int and filter high earners
high_earners = [
    {**emp, "salary": int(emp["salary"])}
    for emp in employees
    if int(emp["salary"]) >= 90_000
]

print("\nHigh earners (≥ $90,000):")
for e in high_earners:
    print(" ", e)

# Average salary by department
from collections import defaultdict

dept_salaries = defaultdict(list)
for emp in employees:
    dept_salaries[emp["department"]].append(int(emp["salary"]))

avg_by_dept = {
    dept: round(sum(salaries) / len(salaries), 2)
    for dept, salaries in dept_salaries.items()
}
print("\nAverage salary by department:", avg_by_dept)


# ── 7e. GRAPH / ADJACENCY PROCESSING ──────────────────────────────────────

# Build an adjacency dict from an edge list
edges = [(0, 1), (0, 2), (1, 3), (2, 3), (3, 4)]
nodes = set(n for edge in edges for n in edge)

adjacency = {
    node: [b for a, b in edges if a == node] +
          [a for a, b in edges if b == node]
    for node in nodes
}
print("\nAdjacency list:")
for node, neighbours in sorted(adjacency.items()):
    print(f"  {node}: {neighbours}")


# ── 7f. CONFIG / ENVIRONMENT PARSING ──────────────────────────────────────

import os

# Simulate env-style string
env_string = "DEBUG=true\nPORT=8080\nHOST=localhost\nSECRET_KEY=abc123"

config = {
    key: value
    for line in env_string.strip().splitlines()
    for key, value in [line.split("=", 1)]
    if not key.startswith("#")
}
print("\nParsed config:", config)


# ── 7g. PIPELINE CHAINING ─────────────────────────────────────────────────

# A chain of transformations — each step is a comprehension
raw_data = [" 42 ", "hello", "  17 ", "world", "100", " -5 "]

pipeline_result = [
    x * 2                            # step 3: double it
    for x in (
        int(s.strip())               # step 2: parse to int
        for s in raw_data
        if s.strip().lstrip("-").isdigit()  # step 1: keep numeric strings
    )
    if x > 0                         # step 4: keep positives only
]

print("\nPipeline result:", pipeline_result)
# [84, 34, 200]


# ──────────────────────────────────────────────────────────────────────────────
# 8. PERFORMANCE: LIST vs GENERATOR
# ──────────────────────────────────────────────────────────────────────────────

import sys

N = 100_000

list_comp = [x ** 2 for x in range(N)]
gen_expr  = (x ** 2 for x in range(N))

print(f"\nList comprehension size : {sys.getsizeof(list_comp):,} bytes")
print(f"Generator expression size: {sys.getsizeof(gen_expr):,} bytes")

# When to prefer generator:
#   - Large or infinite sequences
#   - You only need to iterate once
#   - You're passing to sum(), max(), min(), any(), all()
#   - You want lazy evaluation (compute on demand)

# When to prefer list:
#   - You need random access (indexing)
#   - You need to iterate multiple times
#   - You need len()
#   - You need to mutate elements


# ──────────────────────────────────────────────────────────────────────────────
# 9. COMMON PITFALLS
# ──────────────────────────────────────────────────────────────────────────────

# ❌ Pitfall 1: Walrus operator can help avoid double computation
#    Without walrus — compute expensive_fn() twice:
import random
data = [random.randint(1, 100) for _ in range(20)]

# BAD: calls the expression twice
filtered_bad = [x * 2 for x in data if x * 2 > 50]

# GOOD: use walrus operator (:=) introduced in Python 3.8
filtered_good = [doubled for x in data if (doubled := x * 2) > 50]
print("\nWalrus-filtered (>50):", sorted(filtered_good))

# ❌ Pitfall 2: Too many nestings hurt readability
# If you have 3+ levels of nesting, use a regular loop or a helper function.

# ❌ Pitfall 3: Side effects in comprehensions (avoid!)
# results = [print(x) for x in range(5)]  # Bad: collects Nones, side-effectful

# ✅ Use comprehensions for transformation/filtering, not for side effects.

print("\n✅ All examples ran successfully!")
