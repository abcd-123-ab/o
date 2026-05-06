class Student:
    def __init__(self):
        self.name = input("Enter Name: ")
        self.__marks = []
        for i in range(3):
            m = int(input(f"Enter marks of subject {i+1}: "))
            self.__marks.append(m)


    def calculate_percentage(self):
        return sum(self.__marks) / 3


    def get_grade(self):
        per = self.calculate_percentage()
        if per >= 75:
            return 'A'
        elif per >= 60:
            return 'B'
        elif per >= 40:
            return 'C'
        else:
            return 'F'


    def display_result(self):
        per = self.calculate_percentage()
        if per >= 40:
            print("Pass")
        else:
            print("Fail")




class Result(Student):
    def display_result(self):
        per = self.calculate_percentage()
        grade = self.get_grade()
        print("\nName:", self.name)
        print("Percentage:", per)
        print("Grade:", grade)




# Objects
s1 = Result()
s2 = Result()


s1.display_result()
s2.display_result()
