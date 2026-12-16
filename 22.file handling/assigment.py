# # que 1
# file = open("assigment.txt","w",encoding="utf-8")
# message = file.write("Rahul")
# file.close()
# print(message)

# # que 2
# file = open("assigment.txt","r",encoding="utf-8")
# print(file.read())
# file.close()

# # que 3
# file = open("assigment.txt","r",encoding="utf-8")
# print(repr(file.readline()))
# print(repr(file.readline()))
# file.close()

# # que 4
# file = open("assigment.txt","r",encoding="utf-8")
# print(file.readlines())
# file.close()

# # que 5
# file = open("assigment.txt","a",encoding="utf-8")
# print(file.write("Amit"))
# file.close()

# # que 6
# with open('assigment.txt', 'r', encoding='utf-8') as file:
#     lines = file.readlines()
#     print(len(lines))

# # que 7
# with open("assigment.txt" , "r" , encoding="utf-8") as file:
#     count = 0
#     lens = file.read()
#     word = lens.split()
#     print(len(word))

#  que 8
# with open("assigment.txt","r",encoding="utf-8") as file:
#     count = 0
#     num = file.read()
#     numb = num.split()
#     count+=numb
#     print(count)

# # que 9
# with open("source.txt", "r", encoding="utf-8") as source:
#     s = source.read()

# with open("assigment.txt","w",encoding="utf-8") as destination:
#     destination.write(s)

# # que 10
# with open("../11.break-continue-pass/Practice.md","r",encoding="utf-8")as file:
#     print(file.read())

# # que 11
# with open("numbers.txt", "r") as file:
#     numbers = file.readlines()
# with open("even.txt", "w") as even_file, open("odd.txt", "w") as odd_file:
#     for num in numbers:
#         num = num.strip()
#         num = int(num)
#         if num % 2 == 0:
#             even_file.write(str(num) + "\n")
#         else:
#             odd_file.write(str(num) + "\n")


# # que 12
# with open("assigment.txt","r",encoding="utf-8") as file:
#     msg = file.readlines()
# dm = msg
# print(dm)
# with open("clean.txt","w",encoding="utf-8") as clean:
#     for line in dm:
#         if line.strip():
#             clean.write(line)

# # que 13
# with open("assigment.txt", "r", encoding="utf-8") as file:
#     word = file.read()
#     words = word.lower().split()
#     keyword = "python"
#     count = 0
#     for i in range(len(words)):
#         if keyword.lower() == words[i]:
#             count += 1
#     print(keyword, ":", count)


# que 14
with open("assigment.txt" , "r" , encoding="utf-8") as file:
    word = file.readlines()
    print(word)
    name,marks = word.strip().split()
    print(name,marks)
