# class Person():
#     def __init__(self,name):
#         self.name=name
# p=Person("neha")
# # print(p.name)


# #OBJECT DELETION
# # del p  
# # print(p) #throws the error bcoz p is deleted in above step


# #OBJECT PROPERTY DELETION      
# del p.name
# print(p.name)


#PUBLIC

# class Person():
#     def __init__(self,name):
#         self.name=name
# p=Person("neha")
# print(p.name)


#PRIVATE
# class Account:
#     def __init__(self,acc_no,acc_password):
#         self.acc_no=acc_no
#         self.__acc_password=acc_password   #private - put __ infront of reference varable __acc_password
    
# a1=Account(345,"abc@123")
# print(a1.acc_no)
# print(a1.__acc_password)   #calling out of class - throws error


# class Account:
#     def __init__(self,acc_no,acc_password):
#         self.acc_no=acc_no
#         self.__acc_password=acc_password   #private - put __ infront of reference varable __acc_password
#     def reset_password(self):
#         print(self.__acc_password) #access inside the class
    
# a1=Account(345,"abc@123")
# print(a1.acc_no)
# print(a1.reset_password())  #we can call bcoz of reset_password is in class

#PRIVATE METHOD

# class Person:
#     __name="anonymous"

#     def __hello(self):
#         print("hello person!")  #can't access directly . we to create a new method

#     def welcome(self):
#         self.__hello()

# p1=Person()
# print(p1.welcome())



#INHERITANCE
#single inheritance
# class Car:
#     color="black"
#     @staticmethod
#     def start():
#         print("car started....")
    
#     @staticmethod
#     def stop():
#         print("car stoped....")

# class Toyotacar(Car):
#     def __init__(self,name):
#         self.name=name

# car1=Toyotacar("fortuner")
# car2=Toyotacar("prius")

# print(car1.name)
# # we can access methods from parent class directly by inheritance 
# print(car1.start())

# # can access without method also bcoz its in parent class
# print(car1.color)
    
#multi-level inheritance

# class Car:
#     @staticmethod
#     def start():
#         print("car started....")
    
#     @staticmethod
#     def stop():
#         print("car stoped....")

# class Toyotacar(Car):
#     def __init__(self,brand):
#         self.brand=brand

# class Fortuner(Toyotacar):
#     def __init__(self, type):
#         self.type=type


# car1=Fortuner("disel")
# car1.start()

#multiple inheritance

# class A:
#     varA="welcome to class A"
# class B:
#     varB="welcome to class B"
# class C(A,B):
#     varC="welcome to class C"

# c1=C()

# print(c1.varC)
# print(c1.varB)
# print(c1.varA)


#SUPER KEYWORD

# class Car:
#     #constructor
#     def __init__(self,type):
#         self.type=type
#     @staticmethod
#     def start():
#         print("car started....")
    
#     @staticmethod
#     def stop():
#         print("car stoped....")

# class Toyotacar(Car):
#     def __init__(self,name,type):
#         self.name=name
#         super().__init__(type)
#         super().start()


# car1=Toyotacar("prius","electric")
# print(car1.type)


#CLASS METHOD

# class Person:
#     name="anonymous"

#     # def changeName(self,name):
#     ##     self.name=name
#     #     #to change class attr replace self with class name
#     #     # Person.name=name
#     #     #use self + class
#     #     self.__class__.name="sai"

#     @classmethod
#     def changeName(cls,name):
#         cls.name=name
    
# p=Person()
# p.changeName("sai")
# print(p.name) #sai
# #prints anonymous with self
# print(Person.name) #prints sai with class name


#PROPERTY DECTORATOR

# class Student:
#     def __init__(self,phy,chem,maths):
#         self.phy=phy
#         self.chem=chem
#         self.maths=maths
#         self.percentage=str((self.phy+self.chem+self.maths)/3)+"%"

# st1=Student(98,97,99)
# print(st1.percentage)

# #change the marks
# st1.phy=86
# print(st1.phy) #marks will be changed
# print(st1.percentage) #percentage will not change


# class Student:
#     def __init__(self,phy,chem,maths):
#         self.phy=phy
#         self.chem=chem
#         self.maths=maths
#         self.percentage=str((self.phy+self.chem+self.maths)/3)+"%"

#     def calcPercentage(self):
#         self.percentage=str((self.phy+self.chem+self.maths)/3)+"%"


# st1=Student(98,97,99)
# # print(st1.percentage)

# st1.phy=86
# print(st1.phy) 
# #changes the percentage
# st1.calcPercentage()
# print(st1.percentage)

##using of property decorator


# class Student:
#     def __init__(self,phy,chem,maths):
#         self.phy=phy
#         self.chem=chem
#         self.maths=maths

#     # def calcPercentage(self):
#     #     self.percentage=str((self.phy+self.chem+self.maths)/3)+"%"

#     @property
#     def percentage(self):
#         return str((self.phy+self.chem+self.maths)/3)+"%"



# st1=Student(98,97,99)
# print(st1.percentage)
# #changing of percentage 
# st1.phy=86
# print(st1.percentage) 


#POLYMORPHISM

# class Complex:
#     def __init__(self,real,img):
#         self.real=real
#         self.img=img
#     def showNumber(self):
#         print(self.real,"i +",self.img,"j")

#     def add(self,n2):
#         newReal=self.real+n2.real
#         newImg=self.img+n2.img
#         return Complex(newReal,newImg)
# n1=Complex(1,2)
# n1.showNumber()

# n2=Complex(3,4)
# n2.showNumber()

# n3=n1.add(n2)
# print(n3)
# n3.showNumber()

#Dunder function

# class Complex:
#     def __init__(self,real,img):
#         self.real=real
#         self.img=img
#     def showNumber(self):
#         print(self.real,"i +",self.img,"j")
# #add __ before add and after
#     def __add__(self,n2):
#         newReal=self.real+n2.real
#         newImg=self.img+n2.img
#         return Complex(newReal,newImg)
# n1=Complex(1,2)
# n1.showNumber()

# n2=Complex(3,4)
# n2.showNumber()
# #we can use simple addition operator 
# n3=n1+n2
# print(n3)
# n3.showNumber()


# class Circle:
#     def __init__(self,r):
#         self.r=r
#     def area(self):
#         return (22/7)*self.r**2
#     def perimeter(self):
#         return 2*(22/7)*self.r
# c1=Circle(21)
# print(c1.area())
# print(c1.perimeter())

# class Emp:
#     def __init__(self,role,dept,salary):
#         self.role=role
#         self.dept=dept
#         self.salary=salary
#     def showDetails(self):
#         print("role =",self.role)
#         print("dept =",self.dept)
#         print("salary =",self.salary)

# class Eng(Emp):
#     def __init__(self, name,age):
#         self.name=name
#         self.age=age
#         super().__init__("engineer","IT","90,000")
    

# # e1=Emp("account","finance","80,000")
# # e1.showDetails()

# eng1=Eng("elon musk",40)
# eng1.showDetails()

class Order:
    def __init__(self,item,price):
        self.item=item
        self.price=price
    def __gt__(self,odr2):
        return self.price>odr2.price
odr1=Order("chips",20)
odr2=Order("tea",15)
print(odr1>odr2) #true

