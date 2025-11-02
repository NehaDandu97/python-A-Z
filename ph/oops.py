# class Instructor:
#     follower=0
#     def __init__(self,name,address):
#         self.name=name
#         self.address=address
#         # self.follower=0
#     def display(self,subject):
#         print("hello!")
#         print(f"hi i'm {self.name} and i teach {subject}")
#     def update(self,follower_name):
#         self.follower+=1
# ins1=Instructor("jenny","delhi")
# print(ins1.name)
# print(ins1.address)
# print(ins1.follower)
# ins1.display("python")
# ins1.update("payal")
# print(ins1.follower)


# class Rectangle:
#     def __init__(self,length,width):
#         self.length=length
#         self.width=width
#     def area(self):
#         return self.length*self.width
#     def perimeter(self):
#         return 2*(self.length+self.width)
# r=Rectangle(2,1)
# print(r.area())
# print(r.perimeter())


# class Parent:
#     def eat(self):
#         print("i can eat")
#     def work(self):
#         print("i can work")
# class Child(Parent):
#     pass
# c=Child()
# c.eat()
# c.work()
        
        
# class Parent:
#     def eat(self):
#         print("i can eat")
#     def work(self):
#         print("i can work")
# class Child(Parent):
#     def play(self):
#         print("i can play")
#     def work(self):
#         super().work()
#         print("i can code")
# c=Child()
# c.eat()
# c.play()
# c.work()       
        
        
class Parent:
    def __init__(self,num_heart):
        self.eyes=2
        self.nose=1
        self.num_heart=num_heart
    # def eat(self):
    #     print("i can eat")
    # def work(self):
    #     print("i can work")
class Child(Parent):
    def __init__(self,name,heart):
        super().__init__(heart)
        self.name=name
    def display(self):
        print(f"i'm {self.name} and i have {self.num_heart}")
c=Child("jenny",1)
print(c.eyes)
print(c.nose)
print(c.name)
c.display()
        
        
  
        
        
        
        
        

        
