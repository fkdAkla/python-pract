class Student:
    def __init__(self, name, group, grades:list, tel_number):
        self._name = name
        self._group = group
        self._grades = grades
        self.__tel_number = tel_number

    def add_grade(self, grade):
        self._grades.append(grade)
        
    def get_average(self):
        res = 0
        for g in self._grades:
            res += g
        l = len(self._grades) or 1

        return res / l
    
    def info(self):
        return {
            'name': self._name,
            'group': self._group,
            'grades': self._grades,
            'tel_number': self.__tel_number
        }

st1 = Student("Rustam", "36-63", [], "+788888888")
print(st1.get_average())
st1.add_grade(5)
st1.add_grade(3)
st1.add_grade(4)
st1.add_grade(7)
print(st1.get_average())
print(st1.info())

st2 = Student("Islam", "36-63", [], "+788888888")
print(st2.get_average())
st2.add_grade(3)
st2.add_grade(3)
st2.add_grade(4)
st2.add_grade(7)
print(st2.get_average())
print(st2.info())

st3 = Student("Andrey", "36-63", [], "+788888888")
print(st3.get_average())
st3.add_grade(3)
st3.add_grade(3)
st3.add_grade(6)
st3.add_grade(7)
print(st3.get_average())
print(st3.info())
