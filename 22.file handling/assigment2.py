# # que 1
# import csv
# with open('output.csv', 'r', encoding='utf-8', newline='') as file:
#     reader = csv.DictReader(file)
#     for row in reader:
#         print(row['name'],":", row['marks'])


# # que 2
# import csv
# with open('products.csv','w',encoding='utf-8',newline='') as file:
#     product = csv.writer(file)
#     main = product.writerow(['name','marks'])
#     ans = product.writerows([["Pen", 10], ["Notebook", 50], ["Pencil", 5]])


# # que 3
# import csv
# with open("output.csv","a+",encoding="utf-8",newline="") as file:
#     output = csv.writer(file)
#     output.writerow(['103','Amit'])


# # que 4
# import json
# with open('result.json','r',encoding='utf-8',newline='')as file:
#    student = json.load(file)
# print("Name : ",student["name"])
# print("Age : ",student["age"])
# print("Course : ",student["course"])


# # que 5
# import json
# profile = {"name": "Ravi", "skills": ["Python", "Git"], "active": True}
# with open('profile.json','w',encoding='utf-8')as file:
#     data = json.dump(profile,file,indent=4,ensure_ascii=False)


# # que 6
# import csv
# with open('output.csv', 'r', encoding='utf-8', newline='') as file:
#     output = csv.DictReader(file)
#     marks = [int(row['marks']) for row in output]
#     length = len(marks)
# count = sum(marks)
# avarage = count/length
# print("total : " , count)
# print("Avrage : ",avarage)


# # que 7
# import csv
# with open('students.csv', 'r', encoding='utf-8', newline='') as file:
#     output = csv.DictReader(file)
#     with open('passed.csv', 'w', encoding='utf-8', newline='') as copy:
#         writer = csv.writer(copy)
#         writer.writerow(['name', 'marks'])
#         for row in output:
#             if int(row['marks']) >= 40:
#                 writer.writerow([row['name'], row['marks']])


# # que 8
# import csv
# with open('product.csv', 'r', encoding='utf-8', newline='') as file:
#     output = csv.DictReader(file)
#     inp = input("Enter a product name: ")
#     found = False
#     for row in output:
#         if row['name'].lower() == inp.lower():
#             print(row['name'],":",row['price'])
#             found = True
#             break
#     if not found:
#         print("Product not found")


# # que 9
# import json
# with open('student.json', 'r', encoding='utf-8') as file:
#     output = json.load(file)
#     marks = []
#     for i in range(len(output)):
#         marks.append(output[i]['marks'])
# print(marks)
#     if marks:
#         numb = max(marks)
#         for i in range(len(output)):
#             if output[i]['marks'] == numb:
#                 print(f"{output[i]['name']}: {numb}")
#     else:
#         print("No students found")


# # que 10
# import json
# with open('inventory.json','r',encoding='utf-8') as file:
#     reader = json.load(file)
#     length = len(reader)
#     # print(length)
#     inp = input("Enter a product id: ")
#     inp1 = input("Enter a quantity: ")
#     for item in reader:
#         if str(item.get("id")) == inp:
#             item["quantity"] = int(inp1)
#     with open('inventory.json', 'w', encoding='utf-8') as file:
#         json.dump(reader, file, indent=4,ensure_ascii=False)
#     print(reader)


# # que 11
# import csv
# with open('file.csv','r',encoding='utf-8',newline='') as file:
#     reader = csv.DictReader(file)
#     list = []
#     list.append(reader)
#     for row in reader:
#        hk = row
#        print(hk)
#     # import json
#     # with open('file.json','w',encoding='utf-8') as file:
#     #     write = json.dump(hk,file,indent=4,ensure_ascii=False)


# # extra question
# import json , csv 
# with open("data.json",'r',encoding='utf-8')as file:
#     data = json.load(file)
#     header = []
#     main = []
#     for i in data[0].keys():
#         header.append(i)
#     for j in data:
#         val = []
#         for k in j.values():
#             val.append(k)
#         main.append(val)
#         with open("output.csv","w",encoding="utf-8",newline="")as files:
#                 write = csv.writer(files)
#                 write.writerow(header)
#                 write.writerows(main)