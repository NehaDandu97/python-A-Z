# def single(n):
#     for i in range(n):
#         print("* ",end=" ")
# single(3)

# def single(n):
#     for i in range(n):
#         print("* "*n)
# single(3)

# def single(n,d):
#     for i in range(n):
#         print(f"{d} "*n)
# single(3,5)

# def single(n):
#     for i in range(n):
#         print((str(i+1)+" ")*n)
# single(3)

# def single(n):
#     for i in range(n):
#         print(("A ")*n)
# single(3)

# def single(n):
#     for i in range(n):
#         print((chr(65+i)+" ")*(i+1))
# single(3)

# def single(n):
#     for i in range(n):
#         print((chr(64+n-i)+" ")*(n-i))
# single(3)

# def single(n):
#     for i in range(n):
#         print(("* ")*(i+1))
# single(3)

# def single(n):
#     for i in range(n):
#         print(("* ")*(n-i))
# single(3)

# def single(n):
#     for i in range(n):
#         for j in range(n-i):
#             print(j+1,end=" ")
#         print()
# single(4)

# def single(n):
#     for i in range(n):
#         for j in range(i+1):
#             print(j+1,end=" ")
#         print()
# single(4)

# print even char into uppercase from string
# s="abcd"
# l=list(s)
# le=[]
# for i in range(len(l)):
#     if i%2==0:
#         l[i]=l[i].upper()
# print(l)

# s="neha"
# s=list(s)
# emp=[]
# for i in range(len(s)):
#     if i%2==0:
#         emp.append(s[i].upper())
#     else:
#         emp.append(s[i])
# print(emp)

# s="neha"
# emp=[s[i].upper() if i%2==0 else s[i] for i in range(len(s))]
# print("".join(emp))

# def myfun(s):
#     s=list(s)
#     emp=[]
#     for i in range(len(s)):
#         if i%2==0:
#             emp.append(s[i].upper())
#         else:
#             emp.append(s[i])
#     print("".join(emp))
# myfun("neha")
#     return "".join(emp)
# print(myfun("neha"))
