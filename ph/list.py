# *****************interchange first and last elements in a list*************
# l=[24, 35, 9, 56, 12]
# l[0],l[-1]=l[-1],l[0]
# print(l)

# length=len(l)
# temp=l[0]   #indices starts from 0 
# l[0]=l[length-1]  #length=5  , 5-1=4 0-4
# l[length-1]=temp
# print(l)

# get=l[-1],l[0]
# l[0],l[-1]=get
# print(l)

# s,*m,e=l
# l=[e,*m,s]
# print(l)

# if len(l)>=2:
#     l=l[-1:]+l[1:-1]+l[:1]
# print(l)

# **********************Swap Two Elements in a List************

# l=[23, 65, 19, 90]
# l[1],l[3]=l[3],l[1]
# print(l)

# length=len(l)

# temp=l[1]
# l[1]=l[length-1]
# l[length-1]=temp
# print(l)

# get=l[3],l[1]
# l[1],l[3]=get
# print(l)

# if len(l)>=2:
#     print(l[:1]+l[1:][::-1])


# ***************Swap elements in String list*******************
# l=['Gfg', 'is', 'best', 'for', 'Geeks']
# r=[]
# for i in l:
#     c=i.replace('G','-').replace('e','G').replace('-','e')
#     r.append(c)
# print(r)

# r=", ".join(l)
# r=r.replace('G','-').replace('e','G').replace('-','e').split(', ')
# print(str(r))

# **********************Length of a List in Python**********************
# l=[1, 2, 3, 4, 5]
# print(len(l))
# c=0
# for i in l:
#     c+=1
# print(c)
    
# *****************Maximum of two numbers in Python***************
# a=-1
# b=-4
# print(max(a,b))

# if a<=b:
#     print(b)
# else:
#     print(a)

# x=[b if a<=b else a]
# print(x)

# l=[a,b]
# l.sort()
# print(l[-1])























































