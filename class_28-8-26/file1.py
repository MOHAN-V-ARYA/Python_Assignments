print("Hii : ")
file=open("pythonfile1.txt","w")
# or  with open("pythonfile1.txt","r")

print("file Opened Successfully : \n")
file.write("1st line : \nMCA :")
print("Info Appended Sucessfully : ")

students=['\nMohan V\n','Arya\n','Shivu\n']
file.writelines(students)
file.close()

with open("pythonfile1.txt","a") as file:
    file.write("openned with append mode :")

# with open("pythonfile1.txt","r") as file:
#     content=file.read(4)
#     print(content)

# with open("pythonfile1.txt","r") as file:
#     content1=file.readline()
#     content2=file.readlines(2)
#     print(content1)
#     print(type(content2))
#     print(content2)

# file = open("pythonfile1.txt", "r")
# print(file.tell())
# for line in file:
#     #print(file.tell(int(line-1)))
#     print(line, end="")

# file.close()

with open("pythonfile1.txt", "r") as file:
    for line in file:
        for char in line:
            print(char, end="")
#file =open("pythonfile1.txt","r")

# print("\nFile Name : ",file.name)
# print("File Mode: ",file.mode)
# print("File Closed : ",file.closed)


# with open("pythonfile1.txt","r+") as file:
#     content1=file.read()
#     file.write("\n Thank You : ")
#     content2=file.read()
#     print("\nContent of File : ",content1)
#     print("\nContent of File : ",content2)

# with open("pythonfile1.txt","r+") as file:
#     name =input("Enter the name ")
#     file.write(name)
#     print(file.read())


# split  splitlines  len

# with open("pythonfile1.txt","r") as file:
#     count=0
#     for lines in file:
#         if lines != "\n":
#             count+=1
# print("line count = ",count)



# with open("pythonfile1.txt","r") as file:
#     count=0
#     for char in file:
#         if lines != "\n":
#             count+=1
# print("line count = ",count)



# students=["Mohan","Arya","shivu","vishwa"]
# with open("Amrita_Student.txt","w") as file:
#     print()
#     for student in students:
#         file.write(student+ "\n")


# an MCA dept wnats to store student info such that as:
# roll number, name, course, marks

with open("AMrita_Student.txt","r") as file:
    
