from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

stu=[]

class students(BaseModel):
    name:str
    Enrollment: int
    Course: str
    is_deleted: bool

@app.post("/AddStudent/")
def create_student(student: students):
    stu.append(student.dict())
    return{
        "msg":"Student added successfully",
        "data":stu
    }


@app.get("/GetStudent/")
def get_students():
        return{
        "msg":"Student added successfully",
        "data":stu
    }





@app.get("/getStudentsById/{Enrollment}")
def get_student_by_id(Enrollment: int):
    for student in stu:
        if student["Enrollment"] == Enrollment:
            return{
               "msg": "All products fetched successfully",
               "data": student
            }
    return{
        "msg": "Student not found"
    }



#put method

@app.put("/UpdateStudent/{Enrollment}")
def update(Enrollment: int, up_stu: students):
    for student in stu:
        if student["Enrollment"] == Enrollment:
            student["name"] = up_stu.name
            student["Course"] = up_stu.Course
            return {
                "msg": "Student Data Updated",
                "data": student
            }

    return {
        "msg": "Student not found"
    }


@app.delete("/DeleteStudent/{Enrollment}")
def delete(Enrollment: int):
    for student in stu:
        if student["Enrollment"] == Enrollment:
            stu.remove(student)
            student["is_deleted"]= True
            return {
                "msg": "Student Data Deleted",
                "data": stu
            }

    return {
        "msg": "Student not found"
    }
        
