# # question 1
# a = {"name":"Dhyani","roll_no":112370 , "course":"CSE","city":"Kalol"}
# for key in a.keys():
#     print(key)


# # question 2
# a = {"India":"New Delhi","Canada":"Ottawa","Japan":"Tokyo","Australia":"Canberra","Brazil":"Brasília"}
# for key,value in a.items():
#     print(key,value)


# # question 3
# book = {"title": "Python Basics", "author": "R. Sharma", "price": 450}
# print(book.get("title"))
# print(book.get("price"))
# print(book.get("publisher","Not Available"))


# # question 4
# cart = {"Top":4,"Pants":2,"Book":3,"shoes":2}
# print(cart)
# cart.clear()
# print(cart)


# # question 5
# marks = {"html":95,"css":99,"python":100,"js":99,"figma":98}
# for value in marks.values():
#     mark = value
# len = len(marks)
# total = 0
# total +=mark
# avg = total/len
# maximum = max(marks.values())
# lowest = min(marks.values())
# print("Total Marks:" , total , ", Average Marks:" , avg , ", Highest Marks :" , maximum , ", Lowest Marks :" ,lowest)


# # question 6
# products = {"Book":500,"pen":50,"notebook":120}
# print(products)
# inp = input("Enter a product name: ")
# print(products.get(inp,"product not found"))


# # question 7
# fruits = {"Apple": 120, "Banana": 50, "Mango": 90}
# inp = input("Enter a fruits name: ")
# for key,value in fruits.items():
#     if inp in key:
#         print(fruits.get(inp,"not available"))


# # question 8
# salary = {"Ram":45000,"Kavita":60000,"Dhvani":34000,"Kevin":100000,"Lavnya":85000}
# count = 0
# num = 0
# for keys,values in salary.items():
#     if values>=40000:
#         count+=values
#         num+=1
# print(values)
# print(num)


# # question 9
# numbers = {"a": 11, "b": 24, "c": 37, "d": 48, "e": 50}
# for key,value in numbers.items():
#     if value%2==0:
#         print("Even numbers : ",value)
#     else:
#         print("Odd numbers : " ,value)


# # quetion 10
# price = {"Pen": 10, "Notebook": 50, "Bag": 700, "Bottle": 250}
# quantity_sold = {"Pen": 120, "Notebook": 45, "Bag": 8, "Bottle": 20}
# for key in price:
#     p = price[key]
#     print(p)
#     q = quantity_sold[key]
#     revenue = p*q
#     print(key,revenue)


# # question 11
# students = {
#     "Aisha": {"Maths": 85, "Science": 96, "English": 78},
#     "Rahul": {"Maths": 62, "Science": 58, "English": 70},
#     "Meena": {"Maths": 95, "Science": 92, "English": 98}
# }
# for key,value in students.items():
#     total = 0
#     for mark in value.values():
#         total+=mark
#     persentage = total/3
#     print(key,total,persentage)


# # question 12
# students = {
#     "Aisha": {"Maths": 85, "Science": 96, "English": 78},
#     "Rahul": {"Maths": 62, "Science": 58, "English": 70},
#     "Meena": {"Maths": 95, "Science": 92, "English": 98}
# }
# highest = 0
# name = ""
# for key,value in students.items():
#     total = 0
#     for mark in value.values():
#         total+=mark
#     if total>highest:
#         highest=total
#         name = key
# print(name,highest)


# # question 13
# product = {"pen":500,"Books":3000,"Notebooks":340,"keychain":5}
# total = 0
# for key,value in product.items():
#     if value<10:
#         print(key)
#     total+=value
# print(total)


# # question 14
# phone_book = {"papa":9924964059,"Mummy":9095980048,"Jiya":7778890900,"dada":6351965248,"me":7984933628,"papa2":8734055248}
# inp = input("Enter a name of that person: ")
# print(phone_book.get(inp,"can not found that person"))
# for keys,value in phone_book.items():
#     print(keys)
#     print(keys,value)
# phone_book.clear()
# print(phone_book)


# # question 15
# menu = {"Pizza":250,"Garlic-bread":299,"chocolava-cake":150,"diet-cock":50}
# order = {}
# for key,value in menu.items():
#     print(key,value)
# inp = input("Enter food : ")
# inp2 = int(input("Enter a quantity: "))
# print(menu.get(inp,"not avalabile"))
# total = 0
# grand_total = 0
# for keyys,valuee in menu.items():
#     if inp == keyys:
#         total+=valuee
#         grand_total = total*inp2
# final = "Grand total : ",grand_total
# order.update({"Grand total": grand_total})
# print(order)
# order.clear()