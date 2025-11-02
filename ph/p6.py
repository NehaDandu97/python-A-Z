# def cal(a,b):
#     sum=a+b
#     print(sum)
# cal(5,6)
# cal(15,6)
# cal(54,16)

# def cal_sum(x,y):
#     return x+y
# sum=cal_sum(2,5)
# print(sum)

# def hello():
#     print("hello world")
# hello()
# hello()
# hello()

# def avg(a,b,c):
#     x=(a+b+c)/3
#     print(x)
# avg(2,3,4)

# print("hello",end=" ") #sep=" "
# print("world") #end="\n"

# def mul(a=4,b=2):
#     print(a*b)
# mul()

# def mul(a,b=2):
#     print(a*b)
# mul(4)

# def mul(b,a=4):
#     print(a*b)
# mul(2)

# l1=["hyb","bang","mumb","kol"]
# l2=["hyb","bang"]
# def print_len(list):
#     print(len(list))
# print_len(l1)
# print_len(l2)

# l1=["hyb","bang","mumb","kol"]
# l2=["hyb","bang"]
# def print_len(list):
#     for i in list:
#         print(i,end=" ")
# print_len(l1)
# print_len(l2)

# def fact(n):
#     f=1
#     for i in range(1,n+1):
#         f*=i
#     print(f)
# fact(5)

# def convert(n):
#     print(n*83)
# convert(2)

# def converter(usd_val):
#     inr_val=usd_val*83
#     print(usd_val,"USD=",inr_val,"INR")
# converter(2)

# def e_o(n):
#     if n%2==0:
#         print("even")
#     else:
#         print("odd")
# e_o(5)



#RECURSION


# func
# def show(n):
#     print(n)
# show(29)

# def show(n):
#     if n==0:
#         return 
#     print(n)
    # show(n-1)  #callinf itself
# show(5)

# def show(n):
#     if n==0:
#         return 
#     print(n)
#     show(n-1)  
#     print("end")
# show(5)

# def fact(n):
#     if n==0 or n==1:
#         return 1
#     else:
#         return n*fact(n-1)
# print(fact(5))


# def cal_sum(n):
#     if n==0:
#         return 0
#     else:
#         return cal_sum(n-1)+n
# x=cal_sum(5)
# print(x)

# def print_list(list,ind=0):
#     if (ind==len(list)):
#         return
#     print(list[ind])
#     print_list(list,ind+1)
# f=["apple","banana","cherry"]
# print(f)