students = [
    {"firstname": "Ali", "lastname": "Ahmadi", "sid": "40100001"},
    {"firstname": "Sara", "lastname": "Zarei", "sid": "40100002"},
    {"firstname": "Soheil", "lastname": "Jafari", "sid": "40101234"},
    {"firstname": "Reza", "lastname": "Moradi", "sid": "40105678"},
]

print("Sort by firstname:")
for s in sorted(students, key=lambda x: x["firstname"]):
    print(s)

print("\nSort by lastname:")
for s in sorted(students, key=lambda x: x["lastname"]):
    print(s)

print("\nSort by SID:")
for s in sorted(students, key=lambda x: x["sid"]):
    print(s)
Another student from dev1 branch
Another student from dev1 branch
