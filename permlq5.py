class Person:
    def __init__(self):
        self.name = input("Enter Name : ")
        self.age = input("Enter age : ")
   


class Student(Person):
    def __init__(self):
        super().__init__()
        self.course = input("Enter Course : ")
        self.__fees = int(input("Enter Fees : "))


    @property
    def fees(self):
        return self.__fees




class ScholarshipStudent(Student):
    def __init__(self):
        super().__init__()
        self.marks = int(input("Enter Marks : "))


    def __give_grade(self):
        if self.marks > 75:
            self.grade = "A+"
       
        elif self.marks > 50:
            self.grade = "B+"
       
        elif self.marks > 30:
            self.grade = "C+"
        else:
            self.grade = "Fail"




    def display_result(self):
        print("Name : ",self.name)
        print("Age : ", self.age)
        print("Course : ",self.course)
        print("Fees : ", self.fees)
        print("Marks : ", self.marks)
        self.__give_grade()
        print("Grade : ", self.grade)


        if self.grade == "A+":
            print("Scholarship Granted")
        else:
            print("No Scholarship")


   
obj1 = ScholarshipStudent()
obj1.display_result()


print("-"*30)


obj2 = ScholarshipStudent()
obj2.display_result()

