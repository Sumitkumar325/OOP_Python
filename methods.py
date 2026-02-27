class Student:
    def __init__(self,name,marks):
        self.name=name
        self.marks = marks
        print("new object created")
    
    def welcome(self):
        print("welcome user,",self.name)
    def get_marks(self):
        return self.marks

s1 = Student("Pirkash",77)
s1.welcome()
print(s1.get_marks())