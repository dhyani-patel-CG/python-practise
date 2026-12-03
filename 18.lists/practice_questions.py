# # que 1
# list = [1,2,3,4,5]
# print(list[0])
# print(list[-1])

# # que 2
# list = ["dhyani", "jiya", "prina","shrusti","hiteshree"]
# list[1]="riya"
# print(list)

# # que 3
# list = [
#     [1,2,3],
#     [4,5,6],
#     [7,8,9]
# ]
# for i in range(len(list)):
#     for j in range(len(list[0])):
#         print(list[i][j], end=" ")
#         print()

# # que 4
# list = [1,2,3,4,5]
# list.append(9)
# list.insert(3, 100)
# list.extend([10,20,30])
# print(list)

# # que 5
# list = [1,2,6,4,5]
# list.remove(6)
# list.pop()
# print(list)

# # que 6
# list = [1,2,3,4,5]
# print(1 in list)
# print(100 in list)

# # que 7
# list = [100,90,80,60,50]
# print(len(list))

# # que 8
# list = [0,1,2,3,4,5,6,7,8,9]
# print(list[:6])

# # que 9
# list = [11,12,13,14,15,16,17,18,19,20]
# print(list[::2])

# # que 10
# list = ["a","b","c","d","e","f"]
# print(list[::-1])

# # que 11
# list = [
#     [1,2,3]
# ]
# print(list[0][1])

# # que 12
# list = [
#     [1,2,3],
#     [4,5,6],
#     [7,8,9]
# ]
# for i in range(len(list)):
#     for j in range(len(list[0])):
#         print(list[i][j],end=" ")
#     print()

# # que 13
# matrix = [
#     [10, 20],
#     [30, 40]
# ]
# sum = 0
# for i in matrix:
#     for j in i:
#         sum += j
# print(sum)

# # que 14
# a = [
#     [1, 2],
#     [3, 4]
# ]
# b = [
#     [5, 6],
#     [7, 8]
# ]
# result = [
#     [0, 0],
#     [0, 0]
# ]
# for i in range(2):
#     for j in range(2):
#         result[i][j] = a[i][j] + b[i][j]
# print(result)