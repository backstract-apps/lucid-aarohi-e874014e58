from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Roles(BaseModel):
    role_name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None


class ReadRoles(BaseModel):
    role_name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    role_id: Optional[int]=None
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    status: Optional[str]=None
    is_active: Optional[int]=None
    is_verified: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None


class ReadUsers(BaseModel):
    role_id: Optional[int]=None
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    status: Optional[str]=None
    is_active: Optional[int]=None
    is_verified: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None
    class Config:
        from_attributes = True


class Students(BaseModel):
    student_id: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    major: Optional[str]=None
    enrollment_year: Optional[int]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None


class ReadStudents(BaseModel):
    student_id: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    major: Optional[str]=None
    enrollment_year: Optional[int]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None
    class Config:
        from_attributes = True


class Courses(BaseModel):
    faculty_user_id: Optional[int]=None
    course_code: Optional[str]=None
    course_name: Optional[str]=None
    description: Optional[str]=None
    credits: Optional[float]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None


class ReadCourses(BaseModel):
    faculty_user_id: Optional[int]=None
    course_code: Optional[str]=None
    course_name: Optional[str]=None
    description: Optional[str]=None
    credits: Optional[float]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None
    class Config:
        from_attributes = True


class Enrollments(BaseModel):
    student_id: Optional[int]=None
    course_id: Optional[int]=None
    enrollment_date: Optional[datetime.date]=None
    grade_status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None


class ReadEnrollments(BaseModel):
    student_id: Optional[int]=None
    course_id: Optional[int]=None
    enrollment_date: Optional[datetime.date]=None
    grade_status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None
    class Config:
        from_attributes = True


class AttendanceSessions(BaseModel):
    course_id: Optional[int]=None
    session_date: Optional[datetime.date]=None
    start_time: Optional[Any]=None
    end_time: Optional[Any]=None
    session_type: Optional[str]=None
    topic_covered: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None


class ReadAttendanceSessions(BaseModel):
    course_id: Optional[int]=None
    session_date: Optional[datetime.date]=None
    start_time: Optional[Any]=None
    end_time: Optional[Any]=None
    session_type: Optional[str]=None
    topic_covered: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None
    class Config:
        from_attributes = True


class AttendanceRecords(BaseModel):
    session_id: Optional[int]=None
    student_id: Optional[int]=None
    recorded_by_user_id: Optional[int]=None
    status: Optional[str]=None
    recorded_at: Optional[Any]=None
    notes: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None


class ReadAttendanceRecords(BaseModel):
    session_id: Optional[int]=None
    student_id: Optional[int]=None
    recorded_by_user_id: Optional[int]=None
    status: Optional[str]=None
    recorded_at: Optional[Any]=None
    notes: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None
    class Config:
        from_attributes = True




class PostAttendanceRecords(BaseModel):
    session_id: Optional[int]=None
    student_id: Optional[int]=None
    recorded_by_user_id: Optional[int]=None
    status: Optional[str]=None
    recorded_at: Optional[str]=None
    notes: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PutAttendanceRecordsId(BaseModel):
    id: Optional[int]=None
    session_id: Optional[int]=None
    student_id: Optional[int]=None
    recorded_by_user_id: Optional[int]=None
    status: Optional[str]=None
    recorded_at: Optional[str]=None
    notes: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PostRoles(BaseModel):
    role_name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PostEnrollments(BaseModel):
    student_id: Optional[int]=None
    course_id: Optional[int]=None
    enrollment_date: Optional[Any]=None
    grade_status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PutEnrollmentsId(BaseModel):
    id: Optional[int]=None
    student_id: Optional[int]=None
    course_id: Optional[int]=None
    enrollment_date: Optional[Any]=None
    grade_status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PostStudents(BaseModel):
    student_id: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    major: Optional[str]=None
    enrollment_year: Optional[int]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PutStudentsId(BaseModel):
    id: Optional[int]=None
    student_id: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    major: Optional[str]=None
    enrollment_year: Optional[int]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    role_id: Optional[int]=None
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    status: Optional[str]=None
    is_active: Optional[int]=None
    is_verified: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PostCourses(BaseModel):
    faculty_user_id: Optional[int]=None
    course_code: Optional[str]=None
    course_name: Optional[str]=None
    description: Optional[str]=None
    credits: Optional[Any]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PutCoursesId(BaseModel):
    id: Optional[int]=None
    faculty_user_id: Optional[int]=None
    course_code: Optional[str]=None
    course_name: Optional[str]=None
    description: Optional[str]=None
    credits: Optional[Any]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PutAttendanceSessionsId(BaseModel):
    id: Optional[int]=None
    course_id: Optional[int]=None
    session_date: Optional[Any]=None
    start_time: Optional[str]=None
    end_time: Optional[str]=None
    session_type: Optional[str]=None
    topic_covered: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PostAttendanceSessions(BaseModel):
    course_id: Optional[int]=None
    session_date: Optional[str]=None
    start_time: Optional[str]=None
    end_time: Optional[str]=None
    session_type: Optional[str]=None
    topic_covered: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    role_id: Optional[int]=None
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    status: Optional[str]=None
    is_active: Optional[int]=None
    is_verified: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PutRolesId(BaseModel):
    id: Optional[int]=None
    role_name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True

