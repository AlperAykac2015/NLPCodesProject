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