class Student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
        print("New object created")

    def get_avg(self):
        sum = 0
        for val in self.marks:
            sum+=val
        return sum/3

s1 = Student("Karan",[11,22,33])
print(s1.name)
print(s1.get_avg())
