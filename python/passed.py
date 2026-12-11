students = {"HANA": 85, "SARA": 42, "NOOR": 73, "LINA": 48}

def passed(records):
    return [name for name, score in records.items() if score >= 50]

print(passed(students))   # ['HANA', 'NOOR']
