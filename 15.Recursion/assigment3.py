# # que 1
# def message(n):
#     if n==0:
#         return
#     print("Hello!!!!")
#     message(n-1)
# message(3)

# # que 2
# def numbers(n):
#     if n==0:
#         return 
#     if n%2==0:
#         print(n)
#     numbers(n-1)
# numbers(10)

# # que 3
# def numbers(n):
#     if n==0:
#         return 
#     if n%2==1:
#         print(n)
#     numbers(n-1)
# numbers(10)

# # que 4
# count = 0
# def digit_counter(number,target):
#     if number==0:
#         return
#     num= number%10
#     global count
#     if num==target:
#         count+=1
#     digit_counter(number//10,target)
# digit_counter(5252525,2)
# print(count)

# # que 5
# num = 1
# def digit(n):
#     if n==0:
#         return
#     a = n%10
#     global num
#     num = num*a
#     digit(n//10)
# digit(234)
# print(num)

# # que 6
# def digit_number(n):
#     if n==0:
#         return
#     n//10
#     print(n)
#     digit_number(n//10)
# digit_number(2345)

# # que 7
# def contain_digit(number,target):
#     if number<10:
#         return "False"
#     if number%10==target:
#         print("True")
#     return contain_digit(number//10,target)
# contain_digit(4826,6)

# # que 8
# def string_length(s):
#     if s == "":
#         return 0
#     return 1 + string_length(s[1:])
# print(string_length("coding"))

# # que 9
# count = 0
# def vowels(n):
#     if n == "":
#         return
#     global count
#     if n[0].lower() in "aeiou":
#         count += 1
#     vowels(n[1:])
# vowels("education")
# print(count)

# # que 1o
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