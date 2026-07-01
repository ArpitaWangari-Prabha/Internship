#file = open("student.txt","x")
#file.close()

#Q1
file = open("student.txt","w")
file.write("Arpita Chandan Wangari")
file.close()

#Q2
file = open("student.txt","r")
data = file.read()
print(data)
file.close()

#Q3
file = open("student.txt","a")
file.write("\n City:Pune")
file.close()

#Q4
file = open("student.txt","r")
data = file.readline()
print(data)
file.close()

#Q5
import os
if os.path.exists("student.txt"):
    print("File exists")
else:
    print("File not found")

#Q6
file = open("student.txt","w")
file.write("\nGanesh")
file.write("\nRam")
file.write("\nSoham")
file.write("\nVinit")
file.write("\nReshma")
file = open("student.txt","r")
data = file.read()
print(data)
file.close()
