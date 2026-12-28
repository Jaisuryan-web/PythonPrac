class Student:
  def __init__(self, name, roll,dept):
    self.name = name
    self.roll = roll
    self.dept = dept

  def display(self):
    print(f"Name: {self.name}, Roll_Number: {self.roll}, Department: {self.dept}")

student1 = Student("Jai", 141, "AI&DS")
student2 = Student("Arunaw", 114, "AI&DS")
student3 = Student("Jeeva", 143, "AI&DS")
students = [student1, student2, student3]
for student in students:
    student.display()
