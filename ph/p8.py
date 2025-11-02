# class Student:
#     name="neha"
# s1=Student()
# print(s1)
# print(s1.name)
# s2=Student()
# print(s2.name)

# class Car:
#     color="blue"
#     brand="mercedes"
# c1=Car()
# print(c1.color)
# print(c1.brand)


# CREATING CONSTRUCTOR 


# class Student:
#     name="neha"
#     def __init__(self):
#         print(self)
#         print("creation of constructor")
    
# s1=Student()

# class Student:
#     def __init__(self,full_name):
#         self.name=full_name
#         print("creation of constructor")
    
# s1=Student("neha")
# print(s1.name)


# class Student:
#     def __init__(xxx,full_name):
#         xxx.name=full_name
#         print("creation of constructor")
    
# s1=Student("neha")
# print(s1.name)

# class Student:
#     def __init__(xxx,full_name):
#         xxx.name=full_name
#         print("creation of constructor")
    
# s1=Student("neha")
# print(s1.name)

# s2=Student("sai")
# print(s2.name)

# class Student:
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks
# obj=Student("neha",97)
# print(obj.name,obj.marks)
# obj2=Student("sai",83)
# print(obj2.name,obj2.marks)

 

# class Student:
#     def __init__(self):
#         print("default constructor-with no parameter ")
#         print("can't be excute bcoz of not matching paramerts with obj and obj2")

#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks
#         print("this is parameterized constructor")
# obj=Student("neha",97)
# print(obj.name,obj.marks)
# obj2=Student("sai",83)
# print(obj2.name,obj2.marks)

# class Student:
# # store only one time in memeory
#     college_name="ABC college"
 
#     def __init__(self,name,marks):
# # name,marks are different for students so stored in different times
#         self.name=name
#         self.marks=marks
#         print("this is parameterized constructor")
# obj=Student("neha",97)
# print(obj.name,obj.marks)
# obj2=Student("sai",83)
# print(obj2.name,obj2.marks)
# colllege name is print for obj2
# print(obj2.college_name)
# print(Student.college_name)


# class Student:
#     college_name="ABC college" 
#     name="anonymous" #class attr
 
#     def __init__(self,name,marks):
#         self.name=name #obj attr >class attr
#         self.marks=marks
#         print("this is parameterized constructor")
# obj=Student("neha",97)
# print(obj.name)

#METHOD CREATION 

# class Student:
#     college_name="ABC college" 
#     def __init__(self,name,marks):
#         self.name=name 
#         self.marks=marks
#method creation 
#     def Welcome(self):
#         print("welcome students - method")
        

# obj=Student("neha",97)
# print(obj.name)
# #method call
# obj.Welcome()

# class Student:
#     def __init__(self,name,marks):
#         self.name=name 
#         self.marks=marks
#     def Welcome(self):
#         print("welcome students ",self.name)
#     def get_marks(self):
#         print(self.marks)
        # return self.marks
        

# obj=Student("neha",97)
# obj.Welcome()
# obj.get_marks()
# print(obj.get_marks())

# class Student:
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks
#     def get_avg(self):
#         sum=0
#         for i in self.marks:
#             sum+=i
#         print("hi",self.name,"your avg score is :" , sum/3)
# s1=Student("neha",[97,95,87])
# s1.get_avg()

#change attr
# s1.name="dandu neha"
# s1.get_avg()

# class Student:
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks
#     @staticmethod
#     def hello():
#         print("static method")
#     def get_avg(self):
#         sum=0
#         for i in self.marks:
#             sum+=i
#         print("hi",self.name,"your avg score is :" , sum/3)
# s1=Student("neha",[97,95,87])
# s1.get_avg()
# s1.hello()

# class Car:
#     def __init__(self):
#         self.acc=False
#         self.brk=False
#         self.clutch=False
#     # abstraction hids acc && clutch 
#     def start(self):
#         self.acc=True
#         self.clutch=True
#         print("car started....")
# obj=Car()
# obj.start()


# class Bank():
#     def __init__(self,balanace,account_no):
#         self.balance=balanace
#         self.account_no=account_no
#     def debit(self,amount):
#         self.balance-=amount
#         print("rs" , amount,"was debited")
#         #to print balance after debit using method
#         print("total balance=",self.get_balance())

#     def credit(self,amount):
#         self.balance+=amount
#         print("rs" , amount,"was credited")
#         #to print balance after credit using method
#         print("total balance=",self.get_balance())
#     #creating method for balance 
#     def get_balance(self):
#         return self.balance
    
# obj=Bank(1000,"xx123")
# print(obj.balance)
# print(obj.account_no)
# obj.debit(1000)
# obj.credit(500)