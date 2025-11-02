# s="khokho"
# l=len(s)
# h=l//2
# x=s[::-1]
# if s[:h]==s[h:]:
#         print("sys")
# else:
#     print("no")
# if x==s:
#     print("pal")
# else:
#     print("not pal")


# def pal_str(s):
#     return s==s[::-1]
# def sys_str(s):
#     l=len(s)
#     h=l//2
#     if l%2==0:
#         return s[:h]==s[h:]
#     else:
#         return s[:h]==s[h+1:]
# s="khokho"
# if pal_str(s):
#     print("pal")
# else:
#     print("not pal")
# if sys_str(s):
#     print("sys")
# else:
#     print("not sys")

# s="geeks quiz practice code"
# s=s.split()
# a=s[::-1]
# print(" ".join(a))

# s="geeks quiz practice code"
# s=s.split()[::-1]
# l=[]
# for i in s:
#     l.append(i)
# print(" ".join(l))

# def rev(s):
#     s=s.split()
#     r=" ".join(reversed(s))
#     return r
# s="geeks quiz practice code"
# print(rev(s))


# s="Geeks123For123Geeks"
# a=s.replace("123","")
# print(a)
# for i in s:
#     if i not in '123':
#         print(i,end="")


# ******length*****
# s="abc"
# print(len(s))
# c=0
# for i in s:
#     c+=1
# print(c)

# while s[c:]:
#     c+=1
# print(c)

# c=s.count("")-1
# print(c)

# s=sum(1 for _ in s)
# print(s)

# c=0
# for i,w in enumerate(s):
#     c+=i
# print(c)


# *******avoid spaces******
# s="geeksforgeeks 33 best"
# s=s.split()[::-1]
# a="".join(s)
# print(len(a))


# a=sum(map(len,s.split()))
# print(a)

# x=s.replace(" ","")
# print(len(x))

# c=0
# for i in s:
#     if i==" ":
#         continue 
#     c+=1
# print(c)

# ******even length***
# s="This is a python language"
# s=s.split()
# for i in s:
#     if len(i)%2==0:
#         print(i,end=" ")

# print([i for i in s if len(i)%2==0])

# print([iw for ind,iw in enumerate(s) if len(iw)%2==0])

# r=s.replace(","," ").replace("."," ").split()
# for i in r:
#     if len(i)%2==0:
#         print(i,end=" ")
        
# ********Uppercase Half String****
# s='geeksforgeek' 
# l=len(s)//2
# r=""
# for i in range(len(s)):
#     if i>=l:
#         r+=s[i].upper()
#     else:
#         r+=s[i]
# print(str(r))

# r=s[:l]+s[l:].upper()
# print(r)

# ***********capitalize the first and last character of each word**********

# s="hello world"

# #only first letter
# s=s.split()
# c=map(str.capitalize,s)
# print(list(c))

# s=s.split()
# r=[]
# for i in s:
#     x=i[0].upper()+i[1:-1]+i[-1].upper()
#     r.append(x)
# r=" ".join(r)
# print(r)

# r=""
# for i in s.title().split():
#     r+=(i[:-1]+i[-1].upper())+" "
# print(r)


# *********Contains all Vowels ****
# s="ABeeIghiObhkUul"
# s=s.lower()
# v=set("aeiou")
# ds=set({})
# for i in s:
#     if i in v:
#         ds.add(i)
#     else:
#         pass
# if len(ds)==len(v):
#     print("acc")
# else:
#     print("not")
# **********Number of matching characters*****
# s1="aabcddekll12@"
# s2="bb2211@55k"
# c=0
# for i in s1:
#     if i in s2:
#         c+=1
# print(c)

# d={}
# for i in s1:
#     if i in d:
#         d[i]+=1
#     else:
#         d[i]=1
# c=0
# for i in s2:
#     if i in d and d[i]>0:
#         c+=1
#         d[i]-=1
# print(str(c))
# ****************count number of vowels using sets ******
# s="GeeksforGeeks"
# s=s.lower()
# v=set("aeiou")
# c=0
# for i in s:
#     if i in v:
#         c+=1
# print(c)
# v="aeiou"
# c=0
# for i in v:
#     c+=s.count(i)
# print(c)
# ************Remove All Duplicates************
# s="geeksforgeeks"
# st=set(s)
# print("".join(st))

# c=""
# for i in s:
#     if i not in c:
#         c+=i
#     else:
#         pass
# print(c)

# d={}
# for i in s:
#     if i not in d:
#         d[i]=1
#     else:
#         pass
# print(d)
# a=d.keys()
# print(a)
# for j in d:
#     print(j,end="")
    
# ***************Least Frequent Character in String************
# s="GeeksforGeeks"
# d={}
# for i in s:
#     if i in d:
#         d[i]+=1
#     else:
#         d[i]=1
# r=min(d,key=d.get)
# print(r)

# d={}
# for i in s:
#     d[i]=d.get(i,0)+1
# m=min(d,key=d.get)
# print(m)
# print(d.get('f'))

# *******************string contains any special character****************
# s="Geeks$For$Geeks"
# s.split()
# c=0
# sp="[@_!#$%^&*()<>?/\|}{~:]"
# for i in range(len(s)):
#     if s[i] in sp:
#         c+=1
# if c:
#     print("not")
# else:
#     print("acc")

# f=False
# for i in s:
#     if not (i.isalpha() or i.isdigit() or i==" "):
#         f=True
#         print("not")
#         break
# if not f:
#     print("acc")

# *************words which are greater than given length k****************
# s="hello geeks for geeks is computer science portal"
# s=s.split()
# l=4
# c=[]
# for i in s:
#     if len(i)>l:
#         c.append(i)
# print(c)
    
# print([w for i,w in enumerate(s) if len(w)>l])   

# for i,w in enumerate(s):
#     if len(w)>l:
#         print(i,w)
    
# n=4
# print([i for i in s.split() if len(i)>n])

# ***********removing i-th character from a string***********
# s="geeks"
# r=1
# a=s[:r]
# b=s[r+1:]
# print(a+b)

# for i in range(len(s)):
#     if i==r:
#         s=s.replace(s[i],"",1)
# print(s)

# if r>len(s):
#     print(s)
# a=list(s)
# a.pop(r)
# print("".join(a))

# def remove(string, i):
#     return "".join(string[:i] + string[i+1:])
# print(remove("geeksforgeeks", 2))

# ********************split and join a string*******************

# s="Geeks for Geeks"
# print(s.split())

# s=['Geeks', 'for', 'Geeks']
# print("-".join(s))

# s = 'Geeks for Geeks'
 
# #create an empty list to hold the words
# words = []
 
# #loop through the string until no more spaces are found
# while True:
#     # find the index of the next space in the string
#     space_index = s.find(' ')
#     # if no more spaces are found, add the remaining string to the words list and break the loop
#     if space_index == -1:
#         words.append(s)    
#         break
#     # otherwise, add the word up to the space to the words list and remove it from the string
#     words.append(s[:space_index])
#     s = s[space_index+1:]
 
# #join the words list with '-' and print the resulting string
# joined_string = '-'.join(words)
# print(joined_string)

# ***********given string is binary string or not********************

s="010101010104"
# st=set(s)
# a={"0","1"}
# if st==a or st=={"0"} or st=={"1"}:
#     print("y")
# else:
#     print("n")

# a="01"
# c=0
# for i in s:
#     if i not in a:
#         c=1
#         break
#     else:
#         pass
# if c:
#     print("n")
# else:
#     print("y")


# if (s.count("0")+s.count("1")==len(s)):
#     print("y")
# else:
#     print("n")

# def check(string):
#     if all((letter in "01") for letter in string):
#         return "Yes"
#     return "No"


# *******************Swap commas and dots in a String******************
# s="14, 625, 498.002"
# a=s.replace(",","third")
# a=s.replace(".",",")
# a=s.replace("third",".")
# print(a)


# b="$".join(s.split(", "))
# b=", ".join(s.split("."))
# b=".".join(s.split("$"))
# print(b)

# s1=""
# for i in s:
#     if i==".":
#         s1+=","
#     elif i==",":
#         s1+="."
#     elif i==" ":
#         continue
#     else:
#         s1+=i
# print(s1)

# *************Permutation of a given string ****************

# s="ABC"
# p=[""]
# for c in s:
#     npl=[]
#     for pm in p:
#         for i in range(len(pm)+1):
#             np=pm[:i]+c+pm[i:]
#             npl.append(np)
#     p=npl
# unique=set(p)
# for pm in unique:
#     print(pm)

# ************Check for URL in a String**************
# s="My Profile: https://auth.geeksforgeeks.org/user/Chinmoy%20Lenka/articles in the portal of https://www.geeksforgeeks.org/"
# s=s.split()
# l=[]
# for i in s:
#     if i.startswith("https:") or i.startswith("http:"):
#         l.append(i)
# print(l)

# s=s.split()
# l=[]
# for i in s:
#     # == 0 checks if the index returned by find is exactly 0. This confirms that "https:" is at the very beginning of i.
#     if i.find("https:")==0 or i.find("http:")==0:
#         l.append(i)
# print(l)

# *************Execute a String of Code in Python*******
# code = '"hello"+"world"'
# code = '["a", "b", "c"][1]'
# r=eval(code)
# print(r)


# code = """a = 6 + 5
# print(a)"""
# exec(code)


# code = """def factorial(num):
#               fact = 1
#               for i in range(1, num + 1):
#                   fact = fact * i
#               return fact
# print(factorial(5))"""
# exec(code)






































































































