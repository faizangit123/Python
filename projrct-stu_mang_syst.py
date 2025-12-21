import json

class student:
    def __init__(self, name, age, marks):
        self.name = name
        self.age = age
        self.marks = marks

    def average(self):
        print(sum(self.marks))
        return sum(self.marks) / len(self.marks)

    def dictionary(self):
        return {
            "Name": self.name,
            "age": self.age,
            "marks": self.marks,
            "average": self.average()
        }

student_db = {}

def addstudent():
    marks = []
    name = input("enter students name:-")
    age = int(input("enter students age:-"))
    for i in range(3):
        subject = int(input(f"enter marks for subject {i+1}:-"))
        marks.append(subject)
    s = student(name, age, marks)
    student_db[name] = s.dictionary()
    print("student added successfully")

# keep the real insertDb implementation (writes to file)
def insertDb():
    try:
        with open("students.txt", "w") as file:
            json.dump(student_db, file)
        print("saved in database successfully")
    except Exception as e:
        print("Error while dumping data:", e)

# keep the real loadFromDB implementation (reads from file)
def loadFromDB():
    try:
        with open("students.txt", "r") as file:
            data = json.load(file)
            student_db.update(data)
        print(student_db)
    except Exception as e:
        print("error while loading data from db:", e)
 
def viewstudent():
    for name, details in student_db.items():
        print(f"Name: {name}, Details: {details}")

while True:
    print("1. add student:")
    print("2. insert in db:")
    print("3. load from db")
    print("4. View all students")
    print("5. to exit")
    try:
        choice = int(input("Enter your choice:-"))
    except ValueError:
        print("Please enter a valid number.")
        continue

    if choice == 1:
        addstudent()
    elif choice == 2:
        insertDb()
    elif choice == 3:
        loadFromDB()
    elif choice == 4:
        print("All students in DB:")
        print(json.dumps(student_db, indent=2))
    elif choice == 5:
        print("Exiting...")
        break
    else:
        print("Invalid choice. Try again.")
