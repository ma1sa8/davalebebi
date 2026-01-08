employees = [
    {"name": "Alice", "tasks": [5, 7, 9], "department": "IT"},
    {"name": "Bob", "tasks": [2, 3, 4], "department": "Sales"},
    {"name": "Charlie", "tasks": [8, 7, 6], "department": "IT"},
    {"name": "Diana", "tasks": [9, 8, 10], "department": "Marketing"},
    {"name": "George", "tasks": [2, 7, 6], "department": "IT"}
]

avg_employees = list(map(
    lambda e: {
        "name": e["name"],
        "department": e["department"],
        "average_tasks": sum(e["tasks"]) / len(e["tasks"])
    },
    employees
))

sorted_employees = sorted(
    avg_employees,
    key=lambda e: e["average_tasks"],
    reverse=True
)

best_employee = max(avg_employees, key=lambda e: e["average_tasks"])

it_high_performers = list(filter(
    lambda e: e["department"] == "IT" and e["average_tasks"] > 6,
    avg_employees
))

print(avg_employees)
print("---")
print(sorted_employees)
print("---")
print(best_employee)
print("---")
print(it_high_performers)
