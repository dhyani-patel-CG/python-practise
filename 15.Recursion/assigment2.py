# # que 1
# num = 0
# def even_position(n):
#     if n<10:
#         return n
#     n = n//10
#     global num
#     num = num+n%10
#     even_position(n//10)
# even_position(69874584)
# print(num)

# # que 2
# def reverse_number(n):
#     if n==0:
#         return n
#     num= n%10
#     print(num , end="")
#     n= n//10
#     reverse_number(n)
# reverse_number(4827)

# # que 3
# def palidrome(str,i,j):
#     if i<j:
#         if str[i] != str[j]:
#             return False
#     else:
#         return True
#     i+=1
#     j-=1
#     return palidrome(str,i,j)
# str = "levehl"
# print(palidrome(str,0,len(str)-1))

# # que 4
# def count_char(text, target):
#     if text == "":
#         return 0
#     if text[0] == target:
#         return 1 + count_char(text[1:], target)
#     else:
#         return count_char(text[1:], target)
# print(count_char("promgrmmamming", "m"))

# que 5
