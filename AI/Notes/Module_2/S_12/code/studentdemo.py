class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
    def display(self):
        print("Name: ",self.name)
        print("Marks: ",self.marks)

    def result(self):
        if self.marks >= 40:
            return "Pass"
        else:
            return "Fail"
    
s1 = Student("Amit",78)
s2 = Student("Neha",32)

s1.display()
s2.display()

print( s1.result() )
print( s2.result() )