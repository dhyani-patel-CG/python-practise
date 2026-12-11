# # que 1
# student = {"name":"Asha" ,"age":19}
# print(student)

# # que 2
# info = {"name":"Ravi" , "city":"Pune"}
# print(info["city"])

# # que 3
# product = {"item":"Pen","price":10}
# product["price"]=15
# print(product["price"])

# # que 4
# student = {"name":"Mina"}
# student["course"] = "Python"
# print(student)

# # que 5
# color = {'red': '#f00', 'green': '#0f0', 'blue': '#00f'}
# color.pop("green")
# print(color)

# # que 6
# subject = {"math":90,"science":85,"english":88}
# for key,value in subject.items():
#     print(key,value)

# #  que 7
# details = {'name': 'Arun', 'age': 20}
# print(details.get("city" , "Unknown"))

# # que 8
# items = {'book': 120, 'pen': 15, 'bag': 500}
# a = items['bag']+items['book']+items['pen']
# print(a)

# # que 9
# a = {'a': 1, 'b': 2}
# b = {'b': 5, 'c': 3}
# c = a|b
# print(c)

# que 10


# # que 11
# a = {'Asha': 82, 'Ravi': 95, 'Mina': 88}
# s = max(a.values())
# for  key,value in a.items():
#     if value==s:
#         print(key , value)


# # que 12
# n = {'Asha': {'Math': 90, 'Science': 85}, 'Ravi': {'Math': 78, 'Science': 92}}
# d = n['Ravi']
# e = d['Science']
# print(e)

# # que 13
# s = {'Asha': 101, 'Ravi': 102, 'Mina': 103}
# for key , values in s.items():
#     a = values,key
#     q = {a}
#     print(q)


# # que 14
# a = {'tea': 40, 'coffee': 80, 'juice': 60, 'water': 20}
# s = min(a.values())
# for  value in a.values():
#     if value == s:
#       print(value)


# # que 15
# q = {'Sales': ['Asha', 'Ravi'], 'Tech': ['Mina', 'Ravi']}
# output = {}
# for key,value in q.items():
#     for name in value:
#         if name not in output:
#           output[name]=[]
#         output[name].append(key)

# for key,value in sorted(output.items()):
#    print(f"{ key }:{",".join(value)}")

# prime number
# n = int(input("enter a  number: "))
# for i in range(2,n-1):
#     if n%i==0:
#         print("not a prime number!!!")
#     else:
#         print("prime number!!!")

