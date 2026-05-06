class TheoryMarks:
    def __init__(self):
        self.__theorymarks = int(input("Enter Theory Marks: "))


    @property
    def theorymarks(self):
        return self.__theorymarks




class PracticalMarks:
    def __init__(self):
        self.__practicalmarks = int(input("Enter Practical Marks: "))


    @property
    def practicalmarks(self):
        return self.__practicalmarks




class ResultSystem(TheoryMarks, PracticalMarks):
    def __init__(self):
        self.student_name = input("Enter Student Name: ")
        TheoryMarks.__init__(self)
        PracticalMarks.__init__(self)




    def calculate_total(self):
        self.total = self.theorymarks + self.practicalmarks




    def get_grade(self):
        if self.total >= 75:
            self.grade = "Distinction"
        elif self.total >= 50:
            self.grade = "Pass"
        else:
            self.grade = "Fail"




    def display_result(self):
        self.get_grade()
        print("\nName:", self.student_name)
        print("Theory Marks:", self.theorymarks)
        print("Practical Marks:", self.practicalmarks)
        print("Total:", self.total)
        print("Grade:", self.grade)




obj1 = ResultSystem()
obj1.calculate_total()
obj1.display_result()




obj2 = ResultSystem()
obj2.calculate_total()
obj2.display_result()
