# SEARCHING

#LINEAR SEARCH
# def linear(arr,t):
#     for i in range(len(arr)):
#         if arr[i]==t:
#             return i
#     return -1
            
# arr=[12,13,14,23]
# t=13
# r=linear(arr,t)
# if r!=-1:
#     print("index",r)
# else:
#     print("not found")

#using while loop 

# def linear(arr,target):
#     i=0
#     while i<len(arr):
#         if arr[i]==target:
#             return True
#         i=i+1
#     return False
# a=[12,15,18,23,45]
# t=23
# if linear(a,t):
#     print("found")
# else:
#     print("not found")

#BINARY SEARCH - eles should be sorted
# def binary(arr,t):
#     l=0
#     h=len(arr)-1
#     while l<=h:
#         mid=(l+h)//2
#         if arr[mid]<t:
#             l=mid+1
#         elif arr[mid]==t:
#             return mid
#         else:
#             h=mid-1
#     return -1
# arr=[12,13,14,15,16]
# t=14
# if binary(arr,t):
#     print("found")
# else:
#     print("not found")  

#left and right are included in menthod

# def binary_search(arr,target,left,right):
#     while left<=right:
#         mid=(left+right)//2
#         if arr[mid]==target:
#             return mid
#         elif arr[mid]<target:
#             return binary_search(arr,target,mid+1,right)
#         else:
#             return binary_search(arr,target,left,mid-1)
#     return -1
# arr=[10,20,30,40,50]
# target=30
# r=binary_search(arr,target,0,len(arr)-1)
# if r!=-1:
#     print(f"found {r}")
# else:
#     print("not found")






    


