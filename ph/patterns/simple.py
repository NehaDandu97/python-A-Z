#printing *'s in single line
# n=int(input("enter number : "))
# for i in range(n):
#     print('*',end=" ")

# To print square pattern with * symbols
# n=int(input("enter no of rows: "))
# for i in range(n):
#     print("* "*n)


# def square(n):
#     for i in range(n):
#         print("* "*n)
# square(3)

# def sq(rows):
#     for i in range(rows):
#         for j in range(rows):
#             print("*",end=" ")
#         print()
# sq(3)

#square pattern with provided fixed digit
# n=int(input("enter a number: "))
# for i in range(n):
#     print((str(n)+" ")*n)

# def numsquare(n):
#     for i in range(n):
#         print((str(n)+" ")*n)
# numsquare(3)

# def nosquare(n,d):
#     o=(f'{d}'+" ")*n
#     for i in range(n):
#         print(o)
# nosquare(3,29)

# square pattern with provided fixed digit in every row
# n=int(input("enter a number of rows: "))
# for i in range(n):
#     print((str(i+1)+" ")*n)

# def squarenos(n):
#     for i in range(n):
#         print((str(i+1)+" ")*n)
# squarenos(3)

# To print square pattern with fixed alphabet symbol
# n=int(input("enter no of rows:"))
# for i in range(n):
#     print(("A"+" ")*n)

# def alphasq(n): 
#     for i in range(n):
#         print("A "*n) 
# alphasq(5) 

# Right Angle Triangle pattern with fixed alphabet symbol
# n=int(input("enter no of rows:"))
# for i in range(n):
#     print((chr(65+i)+" ")*(i+1))

# def alphasym(n):
#     for i in range(n):
#         print((chr(65+i)+" ")*(i+1))
# alphasym(4)

# Right Angle Triangle pattern with * symbols
# n=int(input("enter no of rows:"))
# for i in range(n):
#     print(("* ")*(i+1))


# Inverted Right Angle Triangle pattern with * symbols
# def inverright(n):
#     for i in range(n):
#         print(("* ")*(n-i))
# inverright(4)


#Inverted Right Angle Triangle pattern with digits
# def invertdig(n):
#     for i in range(n):
#         for j in range(i+1):
#             print(j+1,end=" ")
#         print()
# invertdig(4)

# def rightdig(n):
#     for i in range(1,n+1):
#         for j in range(1,i+1):
#             print(j,end=" ")
#         print()
# rightdig(4)

# To print Pyramid pattern with fixed digit in every row
#no of spaces in every row: n-i-1
#which symbol : i+1
#How many times : i+1
# def py(n):
#     for i in range(n):
#         print(" "*(n-i-1)+(str(i+1)+" ")*(i+1))
# py(4)


# def py(n):
#     for i in range(n):
#         print(" "*(n-i-1)+("*"+" ")*(i+1))
# py(4)

# def py(n):
#     for i in range(n):
#         print(" "*(n-i-1)+(chr(65+i)+" ")*(i+1))
# py(4)
# Pyramid pattern with alphabet symbols in reverse of dictionary order
#no of spaces in every row: n-i-1
#no of symbols : i+1
# def py(n):
#     for i in range(n):
#         print(" "*(n-i-1),end=" ")
#         for j in range(i+1):
#             print(chr(64+n-j),end=" ")
#         print()       
# py(4)

# def py(n):
#     for i in range(n):
#         print(" "*(n-i-1),end=" ")
#         for j in range(i+1):
#             print(chr(66+j-1),end=" ")
#         print()       
# py(4)

# Right Half Diamond Pattern with alphabet symbols in dictionary order
# no of symbols=i+1
#if the symbol changes in line use another for loop
# which symbol : 65+j
# sec half
# no of rows:n-1
# no of symbols in each row:n-i-1
# which symbol:65+j
# def dia(n):
#     for i in range(n):
#             for j in range(i+1):
#                 print(chr(65+j),end=" ")
#             print()
#     for i in range(n-1):
#         for j in  range(n-i-1):
#              print(chr(65+j),end=" ")
#         print()          
# dia(4)

# To print Inverted Pyramid Pattern with alphabet symbols in dictionary order

# def inpy(n):
#     for i in range(n):
#         print(" "*i,end=" ")
#         for j in range(n-i):
#             print(chr(65+j),end=" ")
#         print()
# inpy(5)

# To print Diamond Pattern with * symbols
#no of spaces : n-i-1
# no of stars:i+1
# sec half
# no of spaces in each row:i+1
# no of stars in each row:n-i-1

# def diamond(n):
#     for i in range(n):
#         print(" "*(n-i-1)+"* "*(i+1))
#     for i in range(n-1):
#         print(" "*(i+1)+"* "*(n-i-1))       
# diamond(3) 

# To print Right Half Diamond Pattern with * symbols
# def halfdia(n):
#     for i in range(n):
#         print("* "*(i+1))
#     for i in range(n-1):
#         print("* "*(n-i-1))
# halfdia(4)

# To print Left Half Diamond Pattern with * symbols
#give two extra spaces (space separator)
# def lefthalfdia(n):
#     for i in range(n):
#         print("  "*(n-i-1)+"* "*(i+1))
#     for i in range(n-1):
#         print("  "*(i+1)+"* "*(n-i-1))

# lefthalfdia(4)

# To print Top Half Hallow Diamond Pattern with * symbols
# no of spaces:n-i-1
#no of spaces in between *'s:2i-1
# def halfhallow(n):
#     for i in range(n):
#         print("  "*(n-i-1)+"* ",end=" ")
#         if i>=1:
#             print("  "*(2*i-1)+"*",end=" ")
#         print()       
# halfhallow(4)

# To print Bottom Half Hallow Diamond Pattern with * symbols
# def halfhallow(n):
#     for i in range(n):
#         print("  "*(n-i-1)+"* ",end=" ")
#         if i>=1:
#             print("  "*(2*i-1)+"*",end=" ")
#         print()       
# halfhallow(4)



# ----------------------------------------------------------------------------------------------------------------------

# def line_stars(n):
#     for i in range(n):
#         print("*",end=" ")
# line_stars(5)

# def rec_star(n):
#     for i in range(n):
#         print("* "*n)
# rec_star(5)

# def rec_star(n):
#     for i in range(n):
#         for j in range(n):
#             print("*",end=" ")
#         print()
# rec_star(5)

# def prov_num(n):
#     for i in range(n):
#         print((str(n)+" ")*n)
# prov_num(5)

# def prov_row(n):
#     for i in range(1,n+1):
#         print((str(i)+" " )*n)
# prov_row(5)

# def fixed_alpha(n):
#     for i in range(n):
#         print("A "*n)
# fixed_alpha(5)

# def rt_aplha(n):
#     for i in range(n):
#         print((chr(97+i)+' ')*(i+1))
# rt_aplha(5)

# def rt_aplha(n):
#     for i in range(n):
#         print((chr(65+i)+' ')*(i+1))
# rt_aplha(5)

# def ivrt_star(n):
#     for i in range(n):
#         print(("* ")*(n-i))
# ivrt_aplha(5)

# def ivrt_digits(n):
#     for i in range(1,n):
#         print((str(i)+" ")*(n-i))
# ivrt_digits(5)

# def invert_digits(n):
#     for i in range(n):
#         for j in range(n-i):
#             print(j+1,end=" ")
#         print()
# invert_digits(5)

# def py_digit(n):
#     for i in range(n):
#         print((' '*(n-i-1))+(str(i+1)+" ")*(i+1))
# py_digit(5)

# def py_aplha(n):
#     for i in range(n):
#         print((" "*(n-i-1))+(chr(65+i)+" ")*(i+1))
# py_aplha(5)

# def rh_diamond(n):
#     for i in range(n):
#         for j in range(i+1):
#             print(chr(65+j),end=" ")
#         print()
#     for i in range(n-1):
#         for j in range(n-i-1):
#             print(chr(65+j),end=" ")
#         print()
# rh_diamond(5)

# def invert_py(n):
#     for i in range(n):
#         print(" "*i,end=" ")
#         for j in range(n-i):
#             print(chr(65+j),end=" ")
#         print()
# invert_py(5)

# def diamond(n):
#     for i in range(n):
#         print((" ")*(n-i-1)+("* ")*(i+1))
#     for i in range(n-1):
#         print((" ")*(i+1)+("* ")*(n-i-1))
# diamond(5)


# def rhalf_diamond(n):
#     for i in range(n):
#         print('* '*(i+1))
#     for i in range(n-1):
#         print('* '*(n-i-1))
# rhalf_diamond(5)

# def lhalf_diamond(n):
#     for i in range(n):
#         print("  "*(n-i-1)+"* "*(i+1))
#     for i in range(n-1):
#         print("  "*(i+1)+"* "*(n-i-1))
# lhalf_diamond(5)

# def halfhallow(n):
#     for i in range(n):
#         print('  '*(n-i-1)+'* ',end=" ")
#         if i>=1:
#             print('  '*(2*i-1)+'*',end=" ")
#         print()
# halfhallow(5)











































































