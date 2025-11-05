import json
counter = 0

class Student:
    def __init__(self, id, name):
        self.id = id
        self.name = name
        self.subjects = {}

    def add_subject(self):
        subject = input("Enter subject name: ")
        try:
            marks = float(input("Enter marks between 0 and 100: "))
            if 0 <= marks <= 100:
                self.subjects[subject] = marks
            else:
                print("Marks must be between 0 and 100.")
        except ValueError:
            print("Invalid input. Marks should be a number.")

    def calculate_average(self):
        if not self.subjects:
            return 0
        total = sum(self.subjects.values())
        count = len(self.subjects)
        return total / count

    def get_grade(self):
        avg = self.calculate_average()
        if avg >= 60:
            return "A"
        elif avg >= 40:
            return "B"
        else:
            return "F"

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "subjects": self.subjects
        }

    @classmethod
    def from_dict(cls, data):
        student = cls(data["id"], data["name"])
        student.subjects = data.get("subjects", {})
        return student


class GradeManager:
    def __init__(self):
        self.students = []
        self.load_from_file() 

    def add_student(self):
        global counter
        counter += 1
        name = input("Enter student name: ")
        student = Student(counter, name)
        try:
            no_of_subjects = int(input("Enter number of subjects: "))
        except ValueError:
            print("Invalid input. Please enter a number.")
            return
        for _ in range(no_of_subjects):
            student.add_subject()
        self.students.append(student)
        print("Student added successfully!")

    def update_scores(self):
        try:
            id1 = int(input("Enter student ID to update: "))
        except ValueError:
            print("Invalid ID. Please enter a number.")
            return
        for s in self.students:
            if s.id == id1:
                s.add_subject()
                print("Subject/marks updated successfully.")
                return
        print("Student with this ID not found.")

    def view_report(self):
        try:
            id1 = int(input("Enter student ID to view report: "))
        except ValueError:
            print("Invalid ID.")
            return
        for s in self.students:
            if s.id == id1:
                print(f"\nReport for {s.name} (ID: {s.id})")
                print("------------------------------------")
                for subject, marks in s.subjects.items():
                    print(f"{subject}: {marks}")
                avg = s.calculate_average()
                print(f"Average: {avg:.2f}")
                print(f"Grade: {s.get_grade()}")
                print("------------------------------------\n")
                return
        print("Student not found.")

    def delete_student(self):
        try:
            id1 = int(input("Enter student ID to delete: "))
        except ValueError:
            print("Invalid ID.")
            return
        for s in self.students:
            if s.id == id1:
                self.students.remove(s)
                print("Student record deleted successfully.")
                return
        print("Student not found.")

    def save_to_file(self):
        try:
            with open("grades.json", "w") as file:
                json.dump([s.to_dict() for s in self.students], file, indent=4)
            print("Data saved successfully to grades.json")
        except Exception as e:
            print("Error saving data:", e)

    def load_from_file(self):
        global counter
        try:
            with open("grades.json", "r") as file:
                data = json.load(file)
                self.students = [Student.from_dict(d) for d in data]
                if self.students:
                    counter = max(s.id for s in self.students)
            print("Data loaded successfully.")
        except FileNotFoundError:
            print("No Student data Found")
        except Exception as e:
            print("Error loading file:", e)


def main():
    G1 = GradeManager()
    while True:
        print("-------- Student Report Card Manager --------")
        print("1. Add Student")
        print("2. Update Scores")
        print("3. View Student Report")
        print("4. Delete Student")
        print("5. Save and Exit")
        try:
            option = int(input("Choose your option: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        match option:
            case 1:
                G1.add_student()
            case 2:
                G1.update_scores()
            case 3:
                G1.view_report()
            case 4:
                G1.delete_student()
            case 5:
                G1.save_to_file()
                print("Data saved successfully.")
                break
            case _:
                print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()
