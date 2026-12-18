# file = open("student.txt", "r", encoding="utf-8")
# total = 0
# count = 0
# for line in file:
#     text = line.strip()
#     if text != "":
#         marks = int(text)
#         total += marks
#         count += 1
# file.close()
# print("Total:", total)
# if count > 0:
#     print("Average:", total / count)
# else:
#     print("No marks available")


# file = open("student.txt", "w", encoding="utf-8")
# file.write("Rahul\n")
# file.write("Priya\n")
# file.close()


# import os
# print(os.getcwd())


# import csv
# with open('students.csv', 'r', encoding='utf-8', newline='') as file:
#     reader = csv.reader(file)
#     for row in reader:
#         print(row)

# import csv
# with open("student.csv","r",encoding="utf-8",newline="") as file:
#     reader = csv.DictReader(file)
#     for row in reader:
#         print(row)

# import csv
# with open("student.csv","r",encoding="utf-8",newline="") as file:
#     reader = csv.DictReader(file)
#     for row in reader:
#         print(row['name'],row['marks'])


# import csv
# with open('output.csv','r',encoding='utf-8',newline='') as file:
#     writer = csv.writer(file)
#     writer.writerow(['subject','name','marks'])


# with open('source.txt','r',encoding='utf-8') as file:
#     text = file.read()
#     keyword = "python"
#     if keyword.lower() in text.lower():
#         print("found")
#     else:
#         print("not found")

# with open('source.txt', 'r', encoding='utf-8') as file:
#     count = 0
#     for line in file:
#         if 'Python' in line:
#             count += 1
#     print(count)


# with open('source.txt', 'r', encoding='utf-8') as file:
#     words = file.read().lower().split()
# frequency = {}
# for word in words:
#     word = word.strip('.,!?;:')
#     if word != '':
#         frequency[word] = frequency.get(word, 0) + 1
# print(frequency)


import json

student = {'name': 'Neha', 'marks': 90, 'passed': True}
with open('result.json', 'w', encoding='utf-8') as file:
    name = json.dump(student, file, indent=4, ensure_ascii=False)
    print(name)
