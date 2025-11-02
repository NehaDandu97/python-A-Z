#SORTING

#INSERTION SORT
# def insertion(arr):
#     n=len(arr)
#     for i in range(1,n):
#         key=arr[i]
#         j=i-1
#         while j>=0 and key<arr[j]:
#             arr[j+1]=arr[j]
#             j-=1
#         arr[j+1]=key
# arr=[40,30,20,10]
# insertion(arr)
# print(arr)


#SELECTION SORT
# def selection(arr):
#     n=len(arr)
#     for i in range(n-1):
#         min=i
#         for j in range(i+1,n):
#             if arr[j]<arr[min]:
#                 min=j
#                 arr[i],arr[min]=arr[min],arr[i]

# arr=[24,41,33,42,17]
# selection(arr)
# print(arr)

# def selection(arr):
#     n=len(arr)
#     for i in range(n-1):
#         min=i
#         for j in range(i+1,n):
## can replace min with i
#             if arr[j]<arr[i]:
#                 min=j
#                 arr[i],arr[min]=arr[min],arr[i]
# arr=[9,8,7,2]
# selection(arr)
# print(arr)

#BUBBLE SORT
# def bubble(arr):
#     n=len(arr)
#     for i in range(n):
#         for j in range(0,n-i-1):
#             if arr[j]>arr[j+1]:
#                 arr[j],arr[j+1]=arr[j+1],arr[j]
# arr=[40,30,20,10]
# bubble(arr)
# print(arr)

