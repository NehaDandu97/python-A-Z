# class Parent:
#     def eyes(self):
#         print("eyes of parent")
#     def nose(self):
#         print("nose of parent")
# class Child(Parent):
#     def color(self):
#         print("different color")
#     def nose(self):
#         super().nose()
#         print("differnt nose")
# c1=Child()
# c1.eyes()
# c1.color()
# c1.nose()

# class Parent:
#     def __init__(self):
#         self.no_eyes=2
#         self.no_nose=1
# class Child(Parent):
#     pass
# c1=Child()
# print(c1.no_eyes)
# print(c1.no_nose)

# class Parent:
#     def __init__(self):
#         self.no_eyes=2
#         self.no_nose=1
# class Child(Parent):
#     def __init__(self,name):
#         self.name=name
#         super().__init__()
# c1=Child("lilly")
# print(c1.name)
# print(c1.no_eyes)
# print(c1.no_nose)

# class Parent:
#     def __init__(self,no_heart):
#         self.no_eyes=2
#         self.no_nose=1
#         self.no_heart=no_heart
# class Child(Parent):
#     def __init__(self,name,heart):
#         self.name=name
#         super().__init__(heart)
#     def dispaly(self):
#         print(f"hi, I am {self.name} and i have {self.no_heart} heart , {self.no_eyes} eyes,{self.no_nose} nose")
# p1=Parent(1)
# print(p1.no_eyes)
# print(p1.no_nose)
# print(p1.no_heart)
# c1=Child("lilly",1)
# print(c1.name)
# print(c1.no_eyes)
# print(c1.no_nose)
# print(c1.no_heart)
# c1.dispaly()


# MUTIPLE INHERITANCE 
# class Parent1:
#     def eyes(self):
#         print("parent1 eyes")
#     def hair(self):
#         print("parent1 hair")
# class Parent2:
#     def nose(self):
#         print("parent2 nose")
#     def hair(self):
#         print("parent2 hair")
# class child(Parent1,Parent2):
#     def hair(self):
#         print("child hair")
# c1=child()
# c1.eyes()
# c1.nose()
# c1.hair()
# Parent2.hair(c1)

# class Parent1:
#     def __init__(self,no_heart):
#         print("calling parent1")
#         self.no_eyes=2
#         self.no_nose=1
#         self.no_heart=no_heart
# class Parent2:
#     def __init__(self,name):
#         print("calling parent2")
#         self.name=name

# class child(Parent1,Parent2):
#     def __init__(self,name,heart,language):
#         Parent1.__init__(self,heart)
#         Parent2.__init__(self,name)
#         self.language=language
#     def display(self):
#         print(f"hi , I'm {self.name} and i have {self.no_heart} heart and I know {self.language} language")
# c1=child("lilly",1,"telugu")
# print(c1.no_nose)
# print(c1.name)
# print(c1.no_heart)
# print(c1.language)
# c1.display()

# MULTI-LEVEL INHERITANCE 

# class Grandparent:
#     def eyes(self):
#         print("black eyes")
#     def color(self):
#         print("grandfather color")
# class Parent(Grandparent):
#     def nose(self):
#         print("small nose")
# class Child(Parent):
#     def color(self):
#         # Grandparent.color(self)
#         super().color()
#         print("normal color")
# class Sibling(Child):
#     def color(self):
#         print("thin hair")
#         # return super().color()   
# c1=Child()
# c1.eyes()
# c1.nose()
# c1.color()
# s1=Sibling()
# s1.eyes()
# s1.color()

# class Grandparent:
#     family=True
#     def __init__(self,no_heart):
#         print("calling init from Grandparent class")
#         self.no_eyes=2
#         self.no_heart=no_heart

# class Parent(Grandparent):
#     def __init__(self,name):
#         print("calling init from parent class")
#         self.name=name

# class Child(Parent):
#     def __init__(self,heart,name,study):
#         Grandparent.__init__(self,heart)
#         Parent.__init__(self,name)
#         self.study=study

# c1=Child(1)
# print(c1.no_eyes)

# c1=Child("lilly")
# print(c1.name)

# c1=Child(1,"lilly","btech")
# print(c1.name)
# print(c1.study)
# print(c1.family)


# Hierarchical Inheritance


# class Parent:
#     def eyes(self):
#         print("black eyes")
# class Child1(Parent):
#     def color(self):
#         print("child1 color")
# class Child2(Parent):
#     def hair(self):
#         print("child2 hair")
# c1=Child1()
# c1.color()
# c1.eyes()
# c2=Child2()
# c2.hair()
# c2.eyes()

# class Parent:
#     def __init__(self,name,age):
#         print("calling init from human class")
#         self.name=name
#         self.age=age
#     def showDetails(self):
#         print(f"name: {self.name} ,age: {self.age}")
# class Child1(Parent):
#     def __init__(self, name, age,location):
#         print("calling init from child 1 class")
#         Parent.__init__(self,name,age)
#         self.location=location
# class Child2(Parent):
#     def __init__(self, name, age,can_dance):
#         print("calling init from child 2 class")
#         super().__init__(name, age)
#         self.know_dance=can_dance
#     def showDetails_child2(self):
#         Parent.showDetails(self)
#         print(f"know_dance:{self.know_dance}")
        
# c1=Child1("macro",25,"hyd")
# print(c1.name)
# print(c1.age)
# print(c1.location)
# c1.showDetails()
# c2=Child2("macro",25,True)
# print(c2.age)
# c2.showDetails()
# print(c2.know_dance)
# c2.showDetails_child2()


# Hybrid inheritance
# class A:
#     def display(self):
#         print("display from A class")
# class B(A):
#     def display(self):
#         print("display from B class")
# class C:
#     def show(self):
#         print("Hi from C class")
# class D(A,C):
#     def display(self):
#         print("display from D class")
#         super().display()
# o1=D()
# o1.display()
# print(D.mro())


# class University:
#     def __init__(self,uni_name):
#         self.uni_name=uni_name
#     def showDetails(self):
#         print(f"name of the university:{self.uni_name}")
# class Course(University):
#     def __init__(self, uni_name,course_name):
#         University.__init__(self,uni_name)
#         self.course_name=course_name
#     def showDetails_c(self):
#         print(f"course name:{self.course_name} and branch name:{self.course_name}")
# class Branch(University):
#     def __init__(self, uni_name,branch_name):
#         super().__init__(uni_name)
#         self.branch_name=branch_name
#     def showDetails_B(self):
#         print(f"Branch name:{self.branch_name} and my name:{self.uni_name}")
# class Student(Course,Branch):
#     def __init__(self, uni_name, course_name,branch_name,student_name):
#         super().__init__(uni_name, course_name)
#         Branch.__init__(self,uni_name,branch_name)
#         self.student_name=student_name
#     def showDetails_S(self):
#         print(f"Student name:{self.student_name} .I'm doing {self.branch_name} and course is {self.course_name} from {self.student_name}")
# class Faculty(Branch):
#     def __init__(self, uni_name, branch_name,fac_name):
#         super().__init__(uni_name, branch_name)
#         self.fac_name=fac_name
#     def showDetails_F(self):
#         print(f"Faculty name {self.fac_name} for branch {self.branch_name}")

# b1=Branch("JNTUH","cse")
# print(b1.uni_name)
# print(b1.branch_name)
# b1.showDetails()
# b1.showDetails_B() 
# c1=Course("JNTU","BTech")
# print(c1.uni_name)   
# print(c1.course_name)
# c1.showDetails()
# c1.showDetails_c()
# s1=Student("JNTHU","Btech","cse","lilly")
# print(s1.student_name)
# print(s1.branch_name)
# print(s1.course_name)
# s1.showDetails_S()
# s1.showDetails()  
# s1.showDetails_c()  
# s1.showDetails_B()  
# f1=Faculty("JNTU","cse","ram sir")
# print(f1.fac_name)
# print(f1.branch_name)
# f1.showDetails_F()

# Diamond Problem in Inheritance | MRO in Python | C3 Linearization Algorithm Python Programming

class A:
    def display(self):
        print("display from A class")
class B(A):
    pass
    # def display(self):
    #     print("display from B class")
class C(A):
    def show(self):
        print("Hi from C class")
    # def display(self):
    #     print("display from C class")
class D(B,C): 
    pass
o1=D()
o1.display()
# print(D.mro())