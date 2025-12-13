class student:
    roll_number=18

    def learn():
        print("learning...")

aashi = student()
print(aashi.roll_number)
japji = student()
print(japji.roll_number)
jass = student()
print(jass.roll_number)

class student :
    roll_number = 8 

    def __init__(self,roll_number):
        self.roll_number = roll_number 

    def learn (self): #class method 
        return "learning"
    
japji = student(148)
print(japji.roll_number)

class faculty:
    pass

prasad = faculty
prasad.skills = ["python","js"]
print(prasad.skills)

kv = faculty()
# print(kv.skills)

faculty.skills=["read"]
print(kv.skills)

class Student:
    roll_number = 11
    def learn(self):
        print("Learning...")


# japji = Student()
# print(saad.roll_number)
# aashi = Student()
# jass  = Student()

class Person:
    def __init__(self, fname, lname):
        self.fname = fname
        self.lname = lname
        
    def print_full_name(self):
        return self.fname + " " + self.lname

class User(Person):
    def _init_(self, fname, lname):
        super()._init_(fname, lname)
        
    def print_full_name(self):
        return self.fname + "and" + self.lname
        
    def set_username(self):
        return self.fname


user_one = User("John", "Smith")
print(user_one.fname)
print(user_one.lname)
print(user_one.print_full_name())
