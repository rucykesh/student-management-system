from student import create_student
def save_student(students):
    file=open("student.txt","w")
    
    for student in students:
        lines=(student["name"]+","+str(student["age"])+
               ","+student["course"]+"\n")
        
        file.write(lines)
        
    file.close()

def load_student(students):
    file=open("student.txt","r")
    data=file.readlines()
    
    for line in data:
        line=line.strip()
        part=line.split(",")
        part[1]=int(part[1])
        print(part)
        student = create_student(
        part[0],
        part[1],
        part[2]
        )
        students.append(student)
    file.close() 
