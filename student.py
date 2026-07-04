def create_student(name,age,course):
    return{
        "name":name,
        "age":age,
        "course":course
        }

def search_student(students,search_name):
    for student_name in students:
        if student_name["name"].lower()==search_name.lower():
           return student_name
        
    return None

    
def update_student(students,updates,new_age,new_course):
    found=False
    for student_update in students:
        if student_update["name"].lower()==updates.lower():
           student_update["age"]=new_age
           student_update["course"]=new_course
           found=True
           break
           
    if not found:
        return False
    else:
        return True

def delete_student(students,delete_name):
    found=False
    for student in students:
        if student["name"].lower()==delete_name.lower():
            students.remove(student)
            found=True
    if not found:
        return False
    else:
        return True


    
        

    

    
