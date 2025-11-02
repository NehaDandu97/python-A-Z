# https://www.shiksha.com/online-courses/articles/for-loop-in-python-examples/#2

# Print the first 10 natural numbers using for loop.
# for i in range(1,11):
#     print(i)

# Python program to print all the even numbers within the given range.
# for i in range(11):
#     if i%2==0:
#         print(i)

# Python program to calculate the sum of all numbers from 1 to a given number.
# sum=0
# for i in range(1,11):
#     sum+=i
# print(sum)

# Python program to calculate the sum of all the odd numbers within the given range.
# sum=0
# for i in range(1,11):
#     if i%2!=0:
#         print(i)
#         sum+=i
# print(sum)

# Python program to print a multiplication table of a given number
# for i in range(1,11):
    # print(2*i)
    # print(str(2) + " x " + str(i) + " = " + str(2 * i))
    # print(f"{2}x{i}={2*i}")

# Python program to display numbers from a list using a for loop.
# l=[11,23,44,56]
# for i in l:
#     print(i)

# Python program to count the total number of digits in a number.
# #x=123
# #x=str(x)
# x="123"
# c=0
# for i in x:
#     c+=1
# print(c)

#  Python program to check if the given string is a palindrome.
# a="madam"
# x=a[::-1]
# if a==x:
#     print("pal")
# else:
#     print("no")


# First Iteration:

# i = "m" (the first character of a).
# r = i + r becomes r = "m" + "", so r is now "m".
# Second Iteration:

# i = "a" (the second character of a).
# r = i + r becomes r = "a" + "m", so r is now "am".
# Third Iteration:

# i = "d" (the third character of a).
# r = i + r becomes r = "d" + "am", so r is now "dam".
# Fourth Iteration:

# i = "a" (the fourth character of a).
# r = i + r becomes r = "a" + "dam", so r is now "adam".
# Fifth Iteration:

# i = "m" (the fifth and final character of a).
# r = i + r becomes r = "m" + "adam", so r is now "madam".



# a="madam"
# r=""
# for i in a:
#     r=i+r
# if a==r:
#     print("pal")
# else:
#     print("no")

# a="str"
# for i in range(len(a)-1,-1,-1):
#     print(a[i])

# a="str"
# for i in a:
#     print(i)

# Python program that accepts a word from the user and reverses it.

# s=input("enter a string : ")
# rev=s[::-1]
# print(rev)

# s=input("enter a string : ")
# for i in range(len(s)-1,-1,-1):
#     print(s[i])

# s=input("enter a string : ")
# r=""
# for i in s:
#     r=i+r
# print(r)

# Python program to check if a given number is an Armstrong number

# n=int(input("enter a number: "))
# x=str(n)
# l=len(x)
# sum=0
# for i in x:
#     sum+=int(i)**l
# # print(sum)
# if sum==int(n):
#     print("amstrong")
# else:
#     print("not arm")

# Python program to count the number of even and odd numbers from a series of numbers.

# c1=0
# c2=0
# for i in range(1,11):
#     if i%2==0:
#         c1+=1
#     else:
#         c2+=1
# print(c1)
# print(c2)


# l=[12,13,2,3,1]
# for i in l:
#     if i%2==0:
#         print(i,"is even")
#     else:
#         print(i,"is odd")

# Python Program to Check if a Number is Prime

# n=int(input("enter a number :"))
# if n<=1:
#     print("not prime")
# else:
#     for i in range(2,int(n**0.5)+1):
#         if n%i==0:
#             print("not prime")
#             break
#     else:
#         print("prime")

# Python program to display all numbers within a range except the prime numbers. 
# # Input range from the user
# start = int(input("Enter the start of the range: "))
# end = int(input("Enter the end of the range: "))

# print(f"Non-prime numbers between {start} and {end}:")

# # Loop through the range
# for n in range(start, end + 1):
#     if n <= 1:
#         print(n, end=" ")
#         continue
    
#     # Assume n is prime, try to prove otherwise
#     for i in range(2, int(n ** 0.5) + 1):
#         if n % i == 0:
#             print(n, end=" ")
#             break


# Python program to get the Fibonacci series between 0 to 50.

# n=50
# f,s=0,1
# for i in range(0,n):
#     if f>n:
#         break
#     print(f)
#     next=f+s
#     f=s
#     s=next


# f=0
# s=1
# for i in range(8):
#     c=f+s
#     f=s
#     s=c
#     print(c)

# Python program to find the factorial of a given number.
# n=5
# fact=1
# for i in range(1,n+1):
#     fact*=i
# print(fact)


# Python program that accepts a string and calculates the number of digits and letters.
# s=input("enter a string: ")
# d=0
# l=0
# for i in s:
#     if i.isdigit():
#         d+=1
#     elif i.isalpha():
#         l+=1
# print(d)
# print(l)


#  Write a Python program that iterates the integers from 1 to 25.

# for i in range(1,25+1):
#     print(i)

# # given range
# given_range = 25
 
# # iterate using a for loop till the
# # given range
# for i in range(given_range+1):
 
#     # if no. is multiple of 4 and 5
#     # print fizzbuzz
#     if i % 4 == 0 and i % 5 == 0:
#         print("fizzbuzz")
 
#         # continue with the loop
#         continue
 
#     # if no. is divisible by 4
#     # print fizz and no by 5
#     if i % 4 == 0 and i%5!=0:
#         print("fizz")
 
#         # continue with the loop
#         continue
#     # if no. is divisible by 5
#     # print buzz and not by 4
#     if i % 5 == 0 and i % 4!= 0:
#         print("buzz")
 
#     else:
 
#         # else just print the no.
#         print(i)


# # Python program to check the validity of password input by users.


# # input password from user
# password = input()
 
# # set up flags for each criteria
# # of a valid password
# has_valid_length = False
# has_lower_case = False
# has_upper_case = False
# has_digits = False
# has_special_characters = False
 
 
# # first verify if the length of password is
# # higher or equal to 8 and lower or equal to 16
# if (len(password) >= 8) and (len(password)<=16):
 
#     has_valid_length = True
 
#     # iterate through each characters
#     # of the password
#     for i in password:
 
#         # check if there are lowercase alphabets
#         if (i.islower()):
#                 has_lower_case = True                   
 
#         # check if there are uppercase alphabets
#         if (i.isupper()):
#                 has_upper_case = True                   
 
#         # check if the password has digits
#         if (i.isdigit()):
#                 has_digits = True                       
 
#         # check if the password has special characters
#         if(i=="@" or i=="$" or i=="_"or i=="#" or i=="^" or i=="&" or i=="*"):
#                 has_special_characters = True           
 
 
# if (has_valid_length==True and has_lower_case ==True and has_upper_case == True and has_digits == True and has_special_characters == True):
#     print("Valid Password")
# else:
#         print("Invalid Password")





# def linear(arr,target):
#     for i in range(len(arr)):
#         if arr[i]==target:
#             return i
#     return -1
# arr=[9,8,7,6]
# target=8
# r=linear(arr,target)
# if r!=-1:
#     print("found",r)
# else:
#     print("not found")



# def binary(arr,target):
#     l=0
#     h=len(arr)-1
#     while l<=h:
#         mid=(l+h)//2
#         if arr[mid]==target:
#             return mid
#         elif arr[mid]<target:
#             l=mid+1
#         else:
#             h=mid-1
#     return -1
# arr=[2,4,5,8]
# target=8
# r=binary(arr,target)
# if r!=-1:
#     print("found",r)
# else:
#     print("not found")


# def insertion(arr):
#     n=len(arr)
#     for i in range(1,n):
#         key=arr[i]
#         j=i-1
#         while j>=0 and key<arr[j]:
#             arr[j+1]=arr[j]
#             j-=1
#         arr[j+1]=key
# arr=[9,8,7,2]
# insertion(arr)
# print(arr)



# def selection(arr):
#     n=len(arr)
#     for i in range(n-1):
#         min=i
#         for j in range(i+1,n):
#             if arr[j]<arr[i]:
#                 min=j
#                 arr[i],arr[min]=arr[min],arr[i]
# arr=[9,8,7,2]
# selection(arr)
# print(arr)

# def bubble(arr):
#     n=len(arr)
#     for i in range(n):
#         for j in range(0,n-i-1):
#             if arr[j]>arr[j+1]:
#                 arr[j],arr[j+1]=arr[j+1],arr[j]
# arr=[9,8,7,2]
# bubble(arr)
# print(arr)


# Simple * Pattern Pyramid
# n=int(input("enter a no of rows: "))
# for i in range(n):
#     print(" "*(n-i-1)+"* "*(i+1))

# Simple Number Pyramid
# n=int(input("enter no of rows:"))
# for i in range(n):
#     print(" "*(n-i-1)+(str(i+1)+" ")*(i+1))


# Simple Alphabet Pyramid
# n=int(input("enter a no of rows: "))
# for i in range(n):
#     print(" "*(n-i-1)+ (chr(65+i)+" ")*(i+1))

# Simple Inverted * Pattern Pyramid
# def invert(n):
#     for i in range(n):
#         print(" "*(i)+"* "*(n-i))
# invert(4)

# Simple Inverted * Pattern Pyramid with fixed digits
# n=int(input("enter a rows: "))
# for i in range(n):
#     print(" "*(i)+(str(i+1)+" ")*(n-i))

#Simple Inverted * Pattern Pyramid with alphabets
# n=int(input("enter a rows: "))
# for i in range(n):
#     print(" "*(i)+(chr(65+i)+" ")*(n-i))

#Simple Inverted * Pattern Pyramid with digits in ascending order
# n=int(input("enter a rows: "))
# for i in range(n):
#     print(" "*(i),end=" ")
#     for j in range(n-i):
#         print((j+1),end=" ")
#     print()

# n=int(input("enter a rows: "))
# for i in range(n):
#     print(" "*(n-i-1),end=" ")
#     for j in range(i+1):
#         print((j+1),end=" ")
#     print()

# n=5
# for i in range(n):
#     print(" "*(n-i-1),end=" ")
#     for j in range(i+1):
#         print(chr(65+j),end=" ")
#     print()

# n=5
# for i in range(n):
#     print(" "*i,end=" ")
#     for j in range(n-i):
#         print(chr(65+j),end=" ")
#     print()

# n=5
# for i in range(n):
#     print(" "*i,end=" ")
#     for j in range(n-i):
#         print((n-j),end=" ")
#     print()

# n=5
# for i in range(n):
#     print(" "*(n-i-1),end=" ")
#     for j in range(i+1):
#         print((j+1),end=" ")
#     print()

#64+n-j  64+5-0=E  64+5-1=D 

# n=5
# for i in range(n):
#     print(" "*i,end=" ")
#     for j in range(n-i):
#         print(chr(64+n-j),end=" ")
#     print()


# n=5
# for i in range(n):
#     print(" "*i,end=" ")
#     for j in range(n-i):
#         print(chr(65+j),end=" ")
#     print()


# n=5
# for i in range(n):
#     print(" "*i,end=" ")
#     for j in range(n-i):
#         print((n-j),end=" ")
#     print()