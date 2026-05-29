#---------------------------------------------------------
#Text File Handling
#---------------------------------------------------------

#writing to a file

# with open("data/notes.txt", "w") as f:

#    f.write("Hello Python")

#reading from a file

# with open("data/notes.txt", "r") as f:

#    content = f.read()

#    print(content)

#appending to a file (adding new content without overwriting)

# with open("data/notes.txt", "a") as f:

#    f.write("\nLearning File Handling")

#reading line by line

# with open("data/notes.txt", "r") as f:

    # for line in f:

        # print(line.strip())  #strip() removes leading/trailing whitespace

#print("\nComplete text file handling operations done.\n")

#----------------------------------------------------
#CSV File Handling
#----------------------------------------------------

#import csv

#Reading from a CSV file
# with open("data/employee.csv", "r") as f: 

    # reader = csv.reader(f)

    # for row in reader:

        # print(row)

#Writing to a CSV file (new file)
# with open("data/new_employee.csv", "w", newline="") as f:

    # writer = csv.writer(f)

    # writer.writerow(["id","name", "department", "salary"])

    # writer.writerow(["1", "Alice", "Law", "50000"])

#appending to a CSV file
# with open("data/new_employee.csv", "a", newline="") as f:

    # writer = csv.writer(f)

    # writer.writerow(["2", "Bob", "Engineering", "60000"])

#Dict Reader

#with open("data/employee.csv", "r") as f:

    # reader = csv.DictReader(f)

    # for row in reader:

        # print(row)

#Dict Writer

#with open("data/new_employee.csv", "w", newline="") as f:

    #fieldnames = ["id", "name", "department", "salary"]

   # writer = csv.DictWriter(f, fieldnames=fieldnames)

    #writer.writeheader()

   # writer.writerow({"id": "1", "name": "Alice", "department": "Law", "salary": "50000"})

# print("\nComplete CSV file handling operations done.\n")

#----------------------------------------------------
#JSON File Handling
#----------------------------------------------------

import json 
# Json writing

# user = {
    # "name": "Ritika",
    # "age": 22
# }

# with open("data/user.json", "w") as f:

    # json.dump(user, f, indent=2)

#Json reading
#with open("data/user.json", "r") as f:

  #  data = json.load(f)

   # print(data)

# print("\nComplete JSON file handling operations done.\n")


#----------------------------------------------------
# Binary File Handling
#-----------------------------------------------------

#binary photo handling

#with open("data/photo.jpg", "rb") as source:

 #   data = source.read()

#with open("data/photo_copy.jpg", "wb") as target:

 #   target.write(data)

# Binary files store data in the form of bytes
# instead of normal readable text.

# "rb" means: read binary mode
# "wb" means: write binary mode

# Binary file handling is used for non-text files like images, videos, and audio.

# print("\nComplete binary file handling operations done.\n")

#----------------------------------------------------
#Path Handling
# ----------------------------------------------------

from pathlib import Path

path = Path("data/note.txt")

print(path.exists())

print(path.name)

print(path.suffix)

print(path.resolve())