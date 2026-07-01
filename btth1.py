from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

class CreateCourse(BaseModel):
    id: int
    code: str
    name: str = Field(min_length = 1)
    duration: int = Field(gt = 0)
    fee: int = Field(ge = 0)

app = FastAPI()

courses = [
    {"id": 1, "code": "PY101", "name": "Python Basic", "duration": 30, "fee": 3000000},
    {"id": 2, "code": "API101", "name": "FastAPI Basic", "duration": 24, "fee": 2500000},
    {"id": 3, "code": "JV101", "name": "Java Basic", "duration": 40, "fee": 4000000}
]

@app.post('/courses')
def add_course(new_course: CreateCourse):
    for course in courses:
        if course['id'] == new_course.id:
            raise HTTPException (
                status_code = 400,
                detail = 'Course ID already exists'
            )
        if course['code'] == new_course.code:
            raise HTTPException (
                status_code = 400,
                detail = 'Course code already exists'
            )

    courses.append({
        'id': new_course.id,
        'code': new_course.code,
        'name': new_course.name,
        'duration': new_course.duration,
        'fee': new_course.fee
    })

    raise HTTPException (
        status_code = 201,
        detail = 'Add course successful'
    )

@app.get('/courses')
def filter_course(keyword: str = None, min_fee: int = None, max_fee: int = None):
    result_list = courses
    if keyword:
        result_list = [course for course in result_list if keyword in course['name'] or keyword in course['code']]
    if min_fee:
        result_list = [course for course in result_list if min_fee <= course['fee']]
    if max_fee:
        result_list = [course for course in result_list if max_fee >= course['fee']]
    raise HTTPException (
        status_code = 200,
        detail = result_list
    )

@app.get('/courses/{course_id}')
def show_course(course_id: int):
    for course in courses:
        if course['id'] == course_id:
            raise HTTPException (
                status_code = 200,
                detail = course
            )
    raise HTTPException (
        status_code = 404,
        detail = 'Course not found'
    )

@app.put('/courses/{course_id}')
def update_course(course_id: int, new_course: CreateCourse):
    for index, course in enumerate(courses):
        if course['id'] == course_id:
            for course in courses:
                if course['code'] == new_course.code:
                    raise HTTPException (
                        status_code = 400,
                        detail = 'Course code already exists'
                    )
            courses[index] = {
                'id': course['id'],
                'code': new_course.code,
                'name': new_course.name,
                'duration': new_course.duration,
                'fee': new_course.fee
            }
            raise HTTPException (
                status_code = 202,
                detail = new_course
            )
    raise HTTPException (
        status_code = 404,
        detail = 'Course not found'
    )

@app.delete('/course/{course_id}')
def delete_course(course_id: int):
    for index, course in enumerate(courses):
        if course['id'] == course_id:
            courses.pop(index)
            raise HTTPException (
                status_code = 202,
                detail = 'Delete completed',
            )
    raise HTTPException (
        status_code = 404,
        detail = 'Course not found'
    )