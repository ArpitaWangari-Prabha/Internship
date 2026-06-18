#file = open("student.txt","x")
#file.close()

file = open("student.txt","w")
file.write("Arpita Chandan Wangari")
file.close()

file = open("student.txt","r")
data = file.read()
print(data)
file.close()

file = open("student.txt","a")
file.write("\n City:Pune")
file.close()

file = open("student.txt","r")
data = file.readline()
print(data)
file.close()

import os
if os.path.exists("student.txt"):
    print("File exists")
else:
    print("File not found")

file = open("student.txt","w")
file.write("\nGanesh")
file.write("\nRam")
file.write("\nSoham")
file.write("\nVinit")
file.write("\nReshma")
file.close()

try:
    file = open("student.txt","w")
except FileNotFoundError as e:
    print("File does not found")
finally:
    print("File operation completed")