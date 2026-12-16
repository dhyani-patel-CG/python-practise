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


file = open("student.txt", "w", encoding="utf-8")
file.write("Rahul\n")
file.write("Priya\n")
file.close()
