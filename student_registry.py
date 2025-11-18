import re

class Student:
    
    def __init__(self, _name, _age= 13, _grade = "12th"):
        self._name = _name
        self._age = _age
        self._grade = _grade

    @property
    def name(self):
        return self._name
    
    @name.setter 
    def name(self, _new_name):
        _new_name = str(_new_name) # edge case is when the test passes 123 it passes it as an int and that fails the isalpha()
        if _new_name.isalpha() and _new_name.istitle() and len(_new_name) >= 3: # string.istitle() string.len() string.isalpha()
            self._name = _new_name
            print(_new_name)
        else:
            print(f"Please verify that the updated name is in Title Case, 3 characters or more, and has no spaces and/or special characters")

    @property
    def age(self):
        return self._age
    
    @age.setter
    def age(self, _new_age): 
        if isinstance(_new_age, int) and _new_age < 18 and _new_age > 11: # age must be an int, age > 11, age < 18
            self._age = _new_age
        else:
            print(f"The age was not accepted. Please check that the age is an integer, is less than 18, and greater than 11.")
        
    @property    
    def grade(self):
        return self._grade
    
    @grade.setter
    def grade(self, _new_grade):
        if re.search(r'(?:9|1[0-2])th', _new_grade): # grade is between 9 and 12 and ends in th
            self._grade = _new_grade
        else:
            print(f"That is not a valid grade. Please verify it is between 9th and 12th grades. It should have the grade number followed by th.")

    def advance(self, years_advanced = True):
        grade_num =  
        if years_advanced == True:
            if self._grade == "12th":
                print(f"Congrats {self._name}, you've graduated!")
            else:
                _new_grade = re.sub(r'\d\d', r'\d\d' + 1, self._grade, flags=re.IGNORECASE)

student1 = Student("TonySoprano", 14, "11th")
student2 = Student("WildBill", 13, "9th")
student3 = Student("DocMcStuffins", 14, "2nd")
student4 = Student("PerryThePlatypus", 16, "10th")
student5 = Student("AceVentura", 15, "11th")
student6 = Student("JasonBourne", 13, "11th")
# print(student1.name)
# student1.name = "Rocky"
# print(student1.name)
# print(student1.age)
# student1.age = 15
# print(student1.age)
# print(student1.grade)
# student1.grade = "12th"
# print(student1.grade)