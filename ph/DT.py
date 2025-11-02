# n=10
# m=20
# o=n+m
# print(o)

# n,m=10,20
# print(n+m)

# a=int(input("enter a number: "))
# print(a%2)

# a=input()
# print(type(a))

# a=int(input())
# print(type(a))

# a=float(input())
# print(type(a))

# a=int(input("enetr a:"))
# b=int(input("enter b:"))
# print(a>=b)

# a=int(input("enetr a:"))
# b=int(input("enter b:"))
# print((a+b)//2)

# s=int(input("enter a num:"))
# print(s**2)
# print(s**3)

# s="python is best"
# print(s[0:9])
# print(s[-1])
# print(s[4:6])
# print(s[0:6:2])
# print(s[:6])
# print(s[6:])
# s="hello"
# s1="world"
# print(s+" "+s1)
# print(s*3)
# print(len(s))

# s="HELLO"
# print(s.lower())
# s="hello"
# print(s.upper())
# s="$$$$$hello world$$$"
# print(s.strip('$'))
# print(s.replace("$","#"))
# print(s.find("h"))
# print(s.count("l"))
# s="hello python lang"
# print(s.split())
# print(s.startswith("h"))
# print(s.endswith("g"))
# s=["apple","is","a","fruit"]
# print(" ".join(s))

# name="sai"
# age=17
# print(f"my name is {name} and age is {age}")
# print("my name is {} and age is {}".format(name,age))
# print("my name is %s and age is %s"%(name,age))
# s=name+" kiran"
# print(s)
# print("sai" in s)
# print("dandu" not in s)

# s='''this is
# multi
# line'''
# print(s)

# s="python"
# for i in s:
#     print(i)

# s=input("enter a name:")
# print("Good afternoon",s)

# name="neha"
# date=10
# letter=f''' Dear {name} 
# you are selected!
# {date}'''
# print(letter)

# s="neha  best"
# b=s.replace(" ","")
# print(b)

# s="Dear\tharry,\nThis \'python course\' is nice .\nThanks"
# print(s)

# s="khokho"
# s1=s[0:(len(s))//2]
# s2=s[(len(s))//2:]
# print(s1==s2)
# print(s==s[::-1])

# def palindrome(s):
#     return s==s[::-1]
# def is_symmertic(s):
#     length=len(s)
#     mid=length//2
#     if length%2==0:
#         return s[:mid]==s[mid:]
#     else:
#         return s[:mid]==s[mid+1:]
# s="amaama"
# if is_symmertic(s):
#     print("sys")
# else:
#     print("not sys")
# if palindrome(s):
#     print("pal")
# else:
#     print("not pal")

# s="Danduneha"
# print(len(s))
# c=0
# for i in s:
#     c+=1
# print(c)
# print(s.count("")-1)

# s="hello world python"
# s=s.split()
# r=s[::-1]
# print(" ".join(r))
# print(" ".join(s.split()[::-1]))

# rev=""
# for i in s[::-1]:
#     rev+=i+" "
# rev=rev.strip()
# print(rev)

# emp_list=[]
# l=[1,2,3,4]
# mixed_list=[1,"apple",4.5,True]
# nested_list=[[1,2,3],[4,5,6]]

# l=[10,20,30,40,50]
# print(l[0])
# print(l[0:3])
# print(l[::2])

# l=[11,12,13,14,15]
# l[0]=111
# print(l)
# l.append(16)
# l.insert(1,122)
# l.remove(15)
# l.pop(2)
# del l[0]
# print(l)

# l1=[1,2,3]
# l2=[4,5,6]
# print(l1+l2)
# print(l1*2)

# l=["apple","banana","cherry"]
# print("apple" in l)
# print("jack" not in l)

# l=[1,2,3,4,5]
# for i in l:
#     print(i)

# l=[1,2,3,4,5]
# for i in l:
#     print(i,end=" ")

# l=[29,7]
# l.append(2004)
# l.insert(2,"july")
# name=["dandu","neha","yadav"]
# l.extend(name)
# l.remove(7)
# l.pop(1)
# x=l.index(29)
# x=l.count(7)
# l.reverse()
# l.sort()
# x=l.copy()
# l.clear()
# print(l)


# l=[[1,2,3],[4,5],[6,7,8,9]]
# print(l[0])
# print(l[0][1])
# print(l[2][2])

# l=[i*2 for i in range(1,6)]
# print(l)

# l=[i for i in range(10) if i%2==0]
# print(l)

# l1=[1,2,3]
# l2=[1,2,3]
# print(l1==l2)
# print(l1 is l2)

# l=list(input("enter fruits: ").split())
# print(l)

# l=list(map(int,input("enter marks: ").split()))
# print(l)

# t=(1,2,3,4)
# # t[1]=20
# print(t)

# l=list(map(int,input("enter nums: ").split()))
# print(sum(l))

# t=(7,0,8,0,0,9)
# print(t.count(0))


# emp_tuple=()
# single_tuple=(1,)
# t=(1,2,3)
# packed_tuple=4,5,6
# mul_tuple=(1,"hello",2.34)
# nested_tuple=((1,2,3),(4,5,6))
# print(nested_tuple[0][1])

# t=(10,20,30,40,50)
# print(t[0])
# print(t[-1])
# print(t[::2])
# print(t[1:4])

# t1=(10,20,30,40,50)
# t2=(60,70,80,90,100)
# print(t1+t2)
# print(t1*2)

# t=("dandu","neha","yadav",29)
# print("neha" in t)
# print(29 not in t)

# t=("hello",12,6.6)
# for i in t:
#     print(i)

# t=("dandu","neha","yadav",29)
# print(t.count(29))
# print(t.index(29))

# packing=10,"hello",5.6
# i,s,f=packing
# print(i,s,f)

# nest_tuple=((10,20,30),(40,50))
# print(nest_tuple[0][0])
# print(nest_tuple[1][0])

# gen_tuple=tuple(i*2 for i in range(1,6))
# print(gen_tuple)

# t=(1,[10,200],"hello",20.56)
# t[1][0]=100
# print(t)

# emp_dic={}
# person={"name":"alice","age":20,"course":"cse"}
# p_dict=dict(name="alice",age=20,course="cse")
# nested_dict={"p1":{"name":"neha","age":20},"p2":{"name":"chethu","age":19}}
# print(emp_dic)
# print(person)
# print(p_dict)
# print(nested_dict)

# person={"name":"alice","age":20,"course":"cse"}
# print(person["name"])
# print(person.get("age"))
# print(person.get("gender","N/A"))

# person={"name":"alice","age":20,"course":"cse","clg":"iare"}
# person["city"]="new york"
# person["age"]=19
# del person["course"]
# print(person)
# p=person.pop("clg")
# print(p)

# person={"name":"alice","age":20,"course":"cse"}
# print("name" in person)
# print("gender" not in person )

# person={"name":"alice","age":20,"course":"cse"}
# for k in person:
#     print(k)
# for v in person.values():
#     print(v)
# for key,val in person.items():
#     print(f"{key}:{val}")

# d={"name":"neha","age":20,"clg":"iare","branch":"cse","gpa":8.71}
# print(d.keys())
# for k in d:
#     print(k)

# print(d["name"])
# print(d.values())
# for v in d.values():
#     print(v)

# for k,v in d.items():
#     print(f"{k}:{v}")

# print(d.get("name"))
# print(d.get("gender","female"))

# d.update({"course":"pyhton","pout":2025})
# print(d)

# print(d.pop("clg"))

# print(d.popitem())

# print(d.clear())

# print(d.copy())

# students={
#     "s1":{"name":"neha","rollno":1,"branch":"cse"},
#     "s2":{"name":"chethu","rollno":2,"branch":"cse"}
# }
# print(students["s1"]["name"])
# students["s3"]={"name":"bhavani","rollno":3,"branch":"ca"}
# print(students)

# dit={i:i*2 for i in range(1,6)}
# print(dit)

# filt={k:v for k,v in dit.items() if v>4}
# print(filt)


# empty_set=set()
# print(empty_set)
# st={1,2,3,4}
# print(st)
# construct_set=set([1,2,3,4,4])
# print(construct_set)
# mixed_set={1,"python",3.14}
# print(mixed_set)

# st={1,2,3,4}
# for i in st:
#     print(i)

# st={1,2,3,4,5}
# st.add(6)
# print(st)
# st.update([9,10])
# print(st)

# st={10,20,30,40}
# st.remove(10)
# st.discard(20)
# st.discard(50)
# x=st.pop()
# st.clear()
# print(st)

# s1={1,2,3,4,100}
# s2={10,20,30,40,100}
# print(s1|s2)
# print(s1.union(s2))

# print(s1&s2)
# print(s1.intersection(s2))

# print(s1-s2)
# print(s1.difference(s2))

# print(s1^s2)
# print(s1.symmetric_difference(s2))

# st={1,2,3.14,"hello"}
# st.add(100)
# st.update([5.5,6.6])
# st.remove(1)
# st.discard(9)
# x=st.pop()
# print(x)
# st.pop()
# st.clear()
# print(st)

# s1={1,2,3,4,100}
# s2={10,20,30,40,100}
# print(s1.issubset(s2))
# print({100}.issubset(s1))
# print(s1.issuperset(s2))
# print(s1.issuperset({1,2,3,4}))
# print(s1.isdisjoint(s2))
# print({1,2,3,4}.isdisjoint({10,20,30,40}))

# frozen=frozenset([1,2,3,4,5])
# print(frozen)

# st={4,5,6}
# print(frozen&st)

# l=[1,1,2,2,3,4]
# u=set(l)
# print(u)

# st={1,2,3,4}
# print(1 in st)
# print(5 in st)




































# d={"hello":"namaskar","good":"achha","bye":"tata"}
# print(d)

# d={"one":1,"two":2,"three":3,"four":4,"one":1}
# print(d)

# s=(18,"18")
# print(s)

# s=set()
# s.add(20)
# s.add(20.0)
# s.add("20")
# print(s)
# print(len(s))

# s={}
# print(type(s))

# d={"neha":"telugu","neha":"korean","chethu":"eng","bhavani":"hindi"}
# print(d)

# d={"sai":"telugu","neha":"korean","chethu":"korean","bhavani":"hindi"}
# print(d)

# s={8,7,12,"harry",[1,2]}
# s[4]=5
# print(s)

# d={"name":["dandu","neha"],"DOB":[29,7,2004]}
# d["name"][1]="Neha"
# d["name"].append("yadav")
# print(d)








































