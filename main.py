from student import (
    create_student, search_student, update_student, delete_student
)

from file_manager import (
    load_student,
    save_student
)
students=[]
   
try:
        load_student(students)
except FileNotFoundError:
        print("no files stored yet")
while True:
    print("========== Student Management ==========")
    print("1. Create Student")
    print("2. Search Student")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Show All Students")
    print("6.  Exit")
    print("========================================")
    while True:
        try:
            ch=int(input("Enter choice :"))
            if ch==range(1,7):
                raise ValueError("enter valid choise")
            break
        except ValueError as error:
            print(error)


    if ch==1:
       while True:
        
        try:
            total=int(input("enter total number of student :"))
            if total<=0:
                raise ValueError("total cannot be nagative or zero")
            break
        except ValueError as error:
                print(error)
        
        
       for _ in range(total):
            try:
               name=input("enter name :")
               if name.strip()=="":
                        raise ValueError("name can not be empty")
               age=int(input("enter age :"))
               if age<=0:
                       raise ValueError("age cannot be empty or zero")
               course=input("enter course")
               if course=="":
                       raise ValueError("course can not be empty")
                    
               s1=create_student(name,age,course)
               students.append(s1)
               print(students)
               

            except ValueError as error:
                print(error)
           
           
    elif ch==2:
        

        search_name=search_student(students,input("search student name :"))
        if search_name is None:
                print("no student found!")
        else:
                print(search_name)
    elif ch==3:
        
        print("before updating student data")
        print(students)
        try:
            
            updates=input("enter name to update :")
            if updates=="":
                raise ValueError("student name can not be empty!")
            search_name=search_student(students,updates)
            if search_name is None:
                print("student name does not exist!")
            else:
                new_age=int(input("enter new_age :"))
                if new_age<=0:
                  raise ValueError("age cannot be empty or zero")
                new_course=input("enter new_course")
                if new_course=="":
                  raise ValueError("course can not be empty")
                update=update_student(students,updates,new_age,new_course)
                if update:
                    print("after updated student data")
                    print(students)
                    print("updated successfuly....")
                
        except ValueError as error:
            print(error)

    elif ch==4:
       
        try:
            delete_name=input("enter name to delete :")
            if delete_name=="":
                raise ValueError("studente name can not be empty!")
            search_name=search_student(students,delete_name)
            if search_name is None:
                print("name does not exist!")
            else:
                deleted=delete_student(students,delete_name)
                print("after deleting name:",students)
                print("deleted successfuly")
        except ValueError as error:
            print(error)
    elif ch==5:
        if not students:
            print("students data is empty")
        else:
            print(students)
            
    elif ch==6:
        break

    else:
        print("enter valid number")

    save_student(students)




