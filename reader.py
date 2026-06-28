import csv
import sys
import os

# Check if enough arguments were given
if len(sys.argv) < 3:
    print("Usage: python reader.py <src> <dst> <changes>")
    quit()

src = sys.argv[1]
dst = sys.argv[2]
changes = sys.argv[3:]

# Check if the source file exists
if not os.path.isfile(src):
    print("Error: File does not exist.")

    folder = os.path.dirname(src)
    if folder == "":
        folder = "."

    print("Files in the same folder:")
    try:
        files = os.listdir(folder)
        for file in files:
            print(file)
    except:
        print("Folder not found.")

    quit()

# Read the CSV file
with open(src, "r", newline="") as file:
    reader = csv.reader(file)
    data = list(reader)

# Make the changes
for change in changes:
    try:
        parts = change.split(",")

        x = int(parts[0])
        y = int(parts[1])
        value = parts[2]

        data[y][x] = value

    except:
        print("Skipping invalid change:", change)

# Print the new CSV
for row in data:
    print(",".join(row))

# Save the new CSV
with open(dst, "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(data)
