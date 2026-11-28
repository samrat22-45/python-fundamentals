# Writing and reading a text file
file_name = "sample_notes.txt"

with open(file_name, "w", encoding="utf-8") as file:
    file.write("Python Fundamentals\n")
    file.write("Practising file handling.\n")

with open(file_name, "r", encoding="utf-8") as file:
    content = file.read()

print("File contents:")
print(content)
