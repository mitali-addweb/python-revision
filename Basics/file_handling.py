with open("notes.txt", "w") as f:
    f.write("Day 1: Learned Python basics\n")
    f.write("Day 2: Practiced loops and conditionals\n")

print("✅ Notes saved successfully!")

with open("notes.txt", "a") as f:
    f.write("Day 3: Started learning file handling\n")

print("✅ New note added!")

with open("notes.txt", "r") as f:
    print("\n📘 Your Notes:")
    for line in f:
        print(line.strip())
