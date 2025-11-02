# f=open("demo.txt","r")
# d=f.read()
# print(d)
# print(type(d))
# f.close()

# f=open("demo.txt","r")
# specific=f.read(5)
# print(specific)
# f.close()

# f=open("demo.txt","r")
# line1=f.readline()
# print(line1)
# f.close()

# f=open("demo.txt","r")
# line1=f.readline()
# print(line1)

# line2=f.readline()
# print(line2)
# f.close()

# f=open("demo.txt","w")
# f.write("i want to overwrite the file demo-This is seen in demo file,1234")
# f.close()

# f=open("demo.txt","a")
# f.write("\ni want to append at end of the file demo-This is seen in demo file with other lines,1234")
# f.close()

# CREATES FILE WITH FILE NAME GIVEN WHEN WRITE AND APPEND MODE USED

# f=open("sample.txt","w")
# f.close()

# f=open("sample.txt","a")
# f.close()

# f=open("demo.txt","r+")
# f.write("abc")
# print(f.read())
# f.close()

# f=open("demo.txt","w+")
# f.write("abc")
# f.close()

# f=open("demo.txt","a+")
# print(f.read())
# f.write("abc")
# f.close()


# ANOTHER SYNTAX
# with open("demo.txt","r") as f:
#     d=f.read()
#     print(d)

# with open("demo.txt","w") as f:
#     f.write("new data")

# with open("demo.txt","r") as f:
#     d=f.read()
#     print(d)

import os 
os.remove("sample.txt")