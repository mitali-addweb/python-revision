import json

# --- Step 1: Read JSON file ---
with open('students.json', 'r') as file:
    data = json.load(file)      
    print("Original Data:")
    print(data)
    print("-" * 40)

# --- Step 2: Access and print values ---
print("Names of all students:")
for student in data["students"]:
    print(student["name"], "-", student["city"])
print("-" * 40)

# --- Step 3: Add a new student record ---
new_student = {"name": "Aarav", "age": 21, "city": "Delhi"}
data["students"].append(new_student)

# --- Step 4: Write updated data back to JSON file ---
with open('students_updated.json', 'w') as file:
    json.dump(data, file, indent=4)

print("✅ New student added successfully!")
print("Updated data written to 'students_updated.json'.")
