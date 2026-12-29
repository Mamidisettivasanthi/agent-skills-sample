from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Student API", version="1.0.0")


class StudentCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    email: str = Field(min_length=3, max_length=254)


class Student(StudentCreate):
    id: int


students: dict[int, Student] = {}
next_id = 1


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/students", response_model=Student, status_code=201)
def create_student(payload: StudentCreate):
    global next_id
    student = Student(id=next_id, **payload.model_dump())
    students[next_id] = student
    next_id += 1
    return student


@app.get("/students", response_model=list[Student])
def list_students():
    return list(students.values())


@app.get("/students/{student_id}", response_model=Student)
def get_student(student_id: int):
    student = students.get(student_id)
    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")
    return student


@app.put("/students/{student_id}", response_model=Student)
def update_student(student_id: int, payload: StudentCreate):
    if student_id not in students:
        raise HTTPException(status_code=404, detail="Student not found")
    student = Student(id=student_id, **payload.model_dump())
    students[student_id] = student
    return student


@app.delete("/students/{student_id}", status_code=204)
def delete_student(student_id: int):
    if student_id not in students:
        raise HTTPException(status_code=404, detail="Student not found")
    del students[student_id]
    return None
