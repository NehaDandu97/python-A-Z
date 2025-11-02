# ARRAY - linear DS 

# import array as arr
# a=arr.array('i',[10,20,30,40,50])
# print(a)
# print(a[0])

# a=arr.array('d',[1,3,5])
# print(a)

#adding element 
# a.append(2.5)
# a.extend([2.2,3.2])

#removing
# a.remove(5)

# Acessing element 
# print(a[0])

#pop - remove last element
# a.pop() #return array after removing last ele
# print(a.pop())  #return only removed ele 

# Iterate
# for i in a:
#     print(i)

# import array as arr
# b=arr.array('i',[1,2,3])
# print(b)
# print(b[0])
# b.append(12)
# print(b)
# b.extend([13])
# print(b)
# b.remove(12)
# print(b)
# b.pop()
# print(b)
# for i in b:
#     print(i)

# NumPy as Arrays
# NumPy supports multi-dimensional arrays and a wide range of operations like mathematical computations, slicing, and more.

# import numpy as np
# Create a 1D NumPy array
# arr=np.array([1,2,3,4,5])
# print(arr)

# Create a 2D NumPy array
# matrix=np.array([[1,2],[3,4]])
# print(matrix)

# arr=np.array([1,2,3,4,5])
# Element-wise operations
# arr=arr*2
# print(arr)

# Slicing
# print(arr[1:4])

# Mathematical operations
# print(np.sum(arr))
# print(np.mean(arr))
# print(np.dot(arr,arr))

# Create a 2D array
# mat=np.array([[1,2,3,4],[5,6,7,8]])
# print(mat)

# Access elements
# print(mat[1,2])

# Slice rows and columns
# print(mat[:,1])


# Lists as Arrays

# arr=[10,20.0,30,40,50,'hello']
# arr.append(60)
# arr.extend([100,110])
# arr.pop()
# print(arr)
# print(arr.pop())
# print(arr.pop(0))
# print(arr[0])
# for i in arr:
#     print(i)



#STACK- linear DS , LIFO,adding and removing from same end 
#Operations - push , pop
#Time complexity - O(1)

# class Stack(object):
#     #initalisation
#     def __init__(self):
#         self.stack=[]
#         self.noofitems=0
#     #checking empty
#     def isEmpty(self):
#         return self.stack==[]
#     #pushing 
#     def push(self,data):
#         self.stack.insert(self.noofitems,data)
#         self.noofitems+=1
#         return '{} pushed into stack'.format(data)
#     #pop
#     def pop(self):
#         self.noofitems-=1
#         data=self.stack.pop(self.noofitems)
#         return '{} pop from stack'.format(data)
#     #size of stack
#     def size(self):
#         return len(self.stack)
    
# #Testing 
# if __name__=='__main__':
#     s=Stack()
#     print(s.push(1))
#     print(s.push(2))
#     print(s.push(3))
#     print(s.push(4))
#     print(s.push(5))
#     print("\n")
#     print(s.pop())
#     print(s.pop())
#     print(" ")
#     print(s.size())


#QUEUE - linear DS , FIFO , Inserting -REAR end(enqueue),Deleting -FRONT end(dequeue)
#Time complexity- O(1)

# class Queue():
#     def __init__(self):
#         self.queue=[]
#     def isEmpty(self):
#         return self.queue==[]
#     def enqueue(self,data):
#         self.queue.insert(0,data)
#         return '{} added to queue'.format(data)
#     def dequeue(self):
#         return self.queue.pop()
#     def size(self):
#         return len(self.queue)
# if __name__=='__main__':
#     q=Queue()
#     print(q.enqueue(10))
#     print(q.enqueue(9))
#     print(q.enqueue(8))
#     print(q.enqueue(7))
#     print(q.enqueue(6))
#     print("")
#     print(q.dequeue())
#     print(q.dequeue())
#     print("")
#     print(q.size())
# -----------------------------------------------------------

# import array as arr
# a=arr.array('d',[1,2,3,4])
# print(a)

# f=arr.array('d',[1.1,2.1,3.1,4.1])
# print(f)

# a=arr.array('i',[1,2,3,4])
# print(a[0])
# a.append(2)
# print(a)
# a.extend([2,2])
# print(a)
# a.pop()
# print(a)
# print(a.pop())
# print(a.pop(0)) 
# for i in a:
#     print(i)


# x=[12,35,1,10,34,1]
# x.sort()
# print(x[-2])


s1="ab"
s2="pqrs"
l1=list(s1)
l2=list(s2)
for i,j in zip(l1,l2):
    print(i)
    print(j)
longest=l1 if len(l1)> len(l2) else l2
for k in longest[len(l2):]:
    print(k)
    








































# class Stack:
#     def __init__(self,stack,items):
#         self.stack=stack
#         self.items=items
#     def isEmpty(self):
#         if self.stack==[]:
#             return True
#         return False
#     def Push(self,data):
#         self.stack.insert(self.items,data)
#         self.items+=1
#         return f'{data} pushed into stack'
#     def Pop(self):
#         self.items-=1
#         data=self.stack.pop(self.items)
#         return f'{data} poped from stack'
#     def Stacksize(self):
#         return len(self.stack)
# o1=Stack([],0)
# # print(o1.stack)
# # print(o1.items)
# print(o1.isEmpty())
# print(o1.Push(1))
# print(o1.Push(2))
# print(o1.Push(3))
# print(o1.Pop())
# print(o1.Pop())
# print("size of stack:",o1.Stacksize()) 


# Stack implementation using list

# stack=[]
# stack.append(10)
# stack.append(20)
# stack.append(30)
# print("elements in stack:",stack)
# print(stack[-1])
# print("popped element:",stack.pop())
# stack.pop()
# print("popped elements",stack)
# print("Is empty?",len(stack)==0)


# Stack Using collections.deque

# from collections import deque
# Stack=deque()
# Stack.append(10)
# Stack.append(20)
# Stack.append(30)
# print("elements in stack:",Stack)
# print("top element:",Stack[-1])
# print("popped element:",Stack.pop())
# print("is Empty?",len(Stack)==0)

# Custom Stack Class

# class Stack:
#     def __init__(self):
#         self.stack=[]
#     def push(self,item):
#         self.stack.append(item)
#         return f"pushed {item} , stack now {self.stack}"
#     def isEmpty(self):
#         return len(self.stack)==0
#     def pop(self):
#         if self.isEmpty():
#             raise IndexError("pop from an empty stack")
#         return self.stack.pop()
#     def peek(self):
#         if self.isEmpty():
#             raise IndexError("peek from an empty stack")
#         return self.stack[-1]
#     def size(self):
#         return len(self.stack)
# s=Stack()
# print(s.push(10))
# print(s.push(20))
# print(s.push(30))
# print("peek element:",s.peek())
# print("popped element:",s.pop())
# print("size of stack:",s.isEmpty())
# print("size of stack:",s.size())

# Example problem

# Pop the top element from the stack (the most recent unmatched opening bracket).
# stack.pop() removes and retrieves the top element.
# Checks if the top (opening bracket) matches the current char (closing bracket):
# For ) → top must be (.
# For ] → top must be [.
# For } → top must be {.
# If there's a mismatch, the function returns False.


# def is_balanced(expression):
#     stack=[]
#     for i in expression:
#         if i in "([{":
#             stack.append(i)
#         elif i in ")]}":
#             if not stack:
#                 return False
#             top=stack.pop()
#             if (i==")" and top!="(") or (i=="]" and top!="[") or (i=="}" and top!="{"):
#                 return False
#     return len(stack)==0
# print(is_balanced("()[]{}"))
# print(is_balanced("([{}])"))
# print(is_balanced("([)]"))
# print(is_balanced("((("))










