# # que 1
# list = [12,7,19,4,25]
# print(list[0])
# print(list[len(list)-1])

# # que 2
# list = ["red","blue","green","yellow"]
# print(list[2])
#print(list[3])

# # que 3
# list = ["Bread","Rice","Pasta","Salad"]
# print(list[-1])

# # que 4
# list = [60,75,80,90]
# list[1]=85
# print(list)

# # que 5
# list = [3 ,6 ,9 ,12 ,15 ,18]
# print(list[:3])

# # que 6
# list = ["a","b","c","d","e"]
# print(list[2:])

# # que 7
# list = [2,4,6,8,10,12,14]
# print(list[::2])

# # que 8
# list = ["p","y","t","h","o","n"]
# print(list[::-1])

# # que 9
# list = [5,10,15]
# list.append(20)
# print(list)

# # que 10
# list = [1,2,3]
# list.extend([4,5])
# print(list)

# # que 11
# list = [4,2,4,7,4,9]
# print(list.count(4))

# # que 12
# list = [8,3,10,1,6]
# list.sort()
# print(list)

# # que 13
# list = [
#     [2,3,0],
#     [11,21,13],
#     [21,22,23]
# ]
# print(list[2][0])

# # que 14
# row  = int(input("enter number of row: "))
# col = int(input("enter number of col: "))
# matrix = []
# for i in range(row):
#     lst=[]
#     for j in range(col):
#         element = int(input(f"enter element at {i,j}"))
#         lst.append(element)
#     matrix.append(lst)
# for i in range(row):
#     # for j in range(col):
#         print(matrix[i])
#     # print()

# # que 15
# a = [
#     [1,2],
#     [3,4]
# ]
# b = [
#     [5,6],
#     [7,8]
# ]
# result = [
#     [0,0],
#     [0,0]
# ]
# for i in range(2):
#     for j in range(2):
#       result[i][j]=a[i][j]+b[i][j]
# print(result)