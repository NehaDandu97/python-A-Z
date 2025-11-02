# d={
#     "name":"neha",
#     "cgpa":8.71,
#     "place":"hyd",
#     "is_adult":True,
#     "sub":["py","java","c"],
#     "topics":("dict","set"),
#     12:1+2
# }
# print(d)
# print(d["name"])
# d["name"]="sai"
# d["surname"]="kiran"
# print(d)
# null_d={}
# print(null_d)
# std={
#     "name":"neha",
#     "sub":{
#         "maths":9,
#         "science":10,
#         "social":9.5
#     }
# }
# print(std)
# print(std["sub"])
# print(std["sub"]["science"])
# print(std.keys())
# print(list(std.keys()))
# print(len(std))
# print(len(list(std.keys())))
# print(std.keys())
# print(list(std.values()))
# print(std.items())
# p=list(std.items())
# print(p[0])
# print(std["name"])
# print(std.get("name"))
# print(std["name2"])   returns error
# print(std.get("name2"))  return null
# std.update({"city":"hyd"})
# print(std)
# new_d={"name":"sai","city":"hyd","country":"india"}
# std.update(new_d)
# print(std)
 


# s={1,2,3,1,"hello","hii"}
# print(s)
# print(len(s))
# emp_set=set()
# print(emp_set)
# s.add(5)
# s.add(2)
# s.add("world")
# s.remove(3)
# s.clear()
# s.pop()
# print(s.pop())
# s1={1,2,3}
# s2={3,4,5}
# print(s1.union(s2))
# print(s1.intersection(s2))


# d1={"cat":"a small animal",
#     "table":["brown","big"]
# }
# print(d1)


# sc={
#     "py","java","js","py","c++","c","c","js"
# }
# print(len(sc))


# d={}
# x=int(input("enter phy marks :"))
# d.update({"phy":x})
# x=int(input("enter maths marks :"))
# d.update({"maths":x})
# x=int(input("enter chem marks :"))
# d.update({"chem":x})
# print(d)

# s2={9,"9.0"}
# print(s2)
# v={
#     ('float',9.0),
#     ('int',9)
# }
# print(v)