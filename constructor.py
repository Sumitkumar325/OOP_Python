# Student class created
class Student:
    college="ABC College"
# Constructor of class created and self parameter passed
    def __init__(self, fullname, marks):
        #self parameter is pointing to the Student() 
        self.name = fullname
        self.marks = marks
        print(self)
        print("Adding new student to database..")

s1 = Student("arjun", 97)
print(s1.name, s1.marks)
s2 = Student("K a R a N", 89)
print(s2.name, s2.marks)
print(s2.college)