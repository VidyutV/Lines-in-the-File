# Program to count number of lines in this file
# Opening a file
file = open("Codingal.txt")
Counter = 0

# Reading from file
content = file.read()
# Splitting content into lines
# And storing them in a list
CoList = content.split("\n")

for i in CoList:
    if i:
        Counter += 1

print("This is number of lines in this file")
print(Counter)
