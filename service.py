from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def get_roles(db: Session):

    query = db.query(models.Roles)

    roles_all = query.all()
    roles_all = (
        [new_data.to_dict() for new_data in roles_all] if roles_all else roles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_all": roles_all},
    }
    return res


async def get_attendance_sessions_id(db: Session, id: int):

    query = db.query(models.AttendanceSessions)
    query = query.filter(and_(models.AttendanceSessions.id == id))

    attendance_sessions_one = query.first()

    attendance_sessions_one = (
        (
            attendance_sessions_one.to_dict()
            if hasattr(attendance_sessions_one, "to_dict")
            else vars(attendance_sessions_one)
        )
        if attendance_sessions_one
        else attendance_sessions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attendance_sessions_one": attendance_sessions_one},
    }
    return res


async def get_attendance_records_id(db: Session, id: int):

    query = db.query(models.AttendanceRecords)
    query = query.filter(and_(models.AttendanceRecords.id == id))

    attendance_records_one = query.first()

    attendance_records_one = (
        (
            attendance_records_one.to_dict()
            if hasattr(attendance_records_one, "to_dict")
            else vars(attendance_records_one)
        )
        if attendance_records_one
        else attendance_records_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attendance_records_one": attendance_records_one},
    }
    return res


async def post_attendance_records(db: Session, raw_data: schemas.PostAttendanceRecords):
    session_id: int = raw_data.session_id
    student_id: int = raw_data.student_id
    recorded_by_user_id: int = raw_data.recorded_by_user_id
    status: str = raw_data.status
    recorded_at: str = raw_data.recorded_at
    notes: str = raw_data.notes
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    record_to_be_added = {
        "notes": notes,
        "status": status,
        "created_at": created_at,
        "is_deleted": is_deleted,
        "session_id": session_id,
        "student_id": student_id,
        "updated_at": updated_at,
        "recorded_at": recorded_at,
        "recorded_by_user_id": recorded_by_user_id,
    }
    new_attendance_records = models.AttendanceRecords(**record_to_be_added)
    db.add(new_attendance_records)
    db.commit()
    db.refresh(new_attendance_records)
    attendance_records_inserted_record = new_attendance_records.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "attendance_records_inserted_record": attendance_records_inserted_record
        },
    }
    return res


async def put_attendance_records_id(
    db: Session, raw_data: schemas.PutAttendanceRecordsId
):
    id: int = raw_data.id
    session_id: int = raw_data.session_id
    student_id: int = raw_data.student_id
    recorded_by_user_id: int = raw_data.recorded_by_user_id
    status: str = raw_data.status
    recorded_at: str = raw_data.recorded_at
    notes: str = raw_data.notes
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    query = db.query(models.AttendanceRecords)
    query = query.filter(and_(models.AttendanceRecords.id == id))
    attendance_records_edited_record = query.first()

    if attendance_records_edited_record:
        for key, value in {
            "id": id,
            "notes": notes,
            "status": status,
            "created_at": created_at,
            "is_deleted": is_deleted,
            "session_id": session_id,
            "student_id": student_id,
            "updated_at": updated_at,
            "recorded_at": recorded_at,
            "recorded_by_user_id": recorded_by_user_id,
        }.items():
            setattr(attendance_records_edited_record, key, value)

        db.commit()
        db.refresh(attendance_records_edited_record)

        attendance_records_edited_record = (
            attendance_records_edited_record.to_dict()
            if hasattr(attendance_records_edited_record, "to_dict")
            else vars(attendance_records_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attendance_records_edited_record": attendance_records_edited_record},
    }
    return res


async def get_roles_id(db: Session, id: int):

    query = db.query(models.Roles)
    query = query.filter(and_(models.Roles.id == id))

    roles_one = query.first()

    roles_one = (
        (roles_one.to_dict() if hasattr(roles_one, "to_dict") else vars(roles_one))
        if roles_one
        else roles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_one": roles_one},
    }
    return res


async def post_roles(db: Session, raw_data: schemas.PostRoles):
    role_name: str = raw_data.role_name
    description: str = raw_data.description
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    record_to_be_added = {
        "role_name": role_name,
        "created_at": created_at,
        "is_deleted": is_deleted,
        "updated_at": updated_at,
        "description": description,
    }
    new_roles = models.Roles(**record_to_be_added)
    db.add(new_roles)
    db.commit()
    db.refresh(new_roles)
    roles_inserted_record = new_roles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_inserted_record": roles_inserted_record},
    }
    return res


async def get_enrollments_id(db: Session, id: int):

    query = db.query(models.Enrollments)
    query = query.filter(and_(models.Enrollments.id == id))

    enrollments_one = query.first()

    enrollments_one = (
        (
            enrollments_one.to_dict()
            if hasattr(enrollments_one, "to_dict")
            else vars(enrollments_one)
        )
        if enrollments_one
        else enrollments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"enrollments_one": enrollments_one},
    }
    return res


async def post_enrollments(db: Session, raw_data: schemas.PostEnrollments):
    student_id: int = raw_data.student_id
    course_id: int = raw_data.course_id
    enrollment_date: datetime.date = raw_data.enrollment_date
    grade_status: str = raw_data.grade_status
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    record_to_be_added = {
        "course_id": course_id,
        "created_at": created_at,
        "is_deleted": is_deleted,
        "student_id": student_id,
        "updated_at": updated_at,
        "grade_status": grade_status,
        "enrollment_date": enrollment_date,
    }
    new_enrollments = models.Enrollments(**record_to_be_added)
    db.add(new_enrollments)
    db.commit()
    db.refresh(new_enrollments)
    enrollments_inserted_record = new_enrollments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"enrollments_inserted_record": enrollments_inserted_record},
    }
    return res


async def put_enrollments_id(db: Session, raw_data: schemas.PutEnrollmentsId):
    id: int = raw_data.id
    student_id: int = raw_data.student_id
    course_id: int = raw_data.course_id
    enrollment_date: datetime.date = raw_data.enrollment_date
    grade_status: str = raw_data.grade_status
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    query = db.query(models.Enrollments)
    query = query.filter(and_(models.Enrollments.id == id))
    enrollments_edited_record = query.first()

    if enrollments_edited_record:
        for key, value in {
            "id": id,
            "course_id": course_id,
            "created_at": created_at,
            "is_deleted": is_deleted,
            "student_id": student_id,
            "updated_at": updated_at,
            "grade_status": grade_status,
            "enrollment_date": enrollment_date,
        }.items():
            setattr(enrollments_edited_record, key, value)

        db.commit()
        db.refresh(enrollments_edited_record)

        enrollments_edited_record = (
            enrollments_edited_record.to_dict()
            if hasattr(enrollments_edited_record, "to_dict")
            else vars(enrollments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"enrollments_edited_record": enrollments_edited_record},
    }
    return res


async def get_students_id(db: Session, id: int):

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.id == id))

    students_one = query.first()

    students_one = (
        (
            students_one.to_dict()
            if hasattr(students_one, "to_dict")
            else vars(students_one)
        )
        if students_one
        else students_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_one": students_one},
    }
    return res


async def post_students(db: Session, raw_data: schemas.PostStudents):
    student_id: str = raw_data.student_id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    email: str = raw_data.email
    major: str = raw_data.major
    enrollment_year: int = raw_data.enrollment_year
    status: str = raw_data.status
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    record_to_be_added = {
        "email": email,
        "major": major,
        "status": status,
        "last_name": last_name,
        "created_at": created_at,
        "first_name": first_name,
        "is_deleted": is_deleted,
        "student_id": student_id,
        "updated_at": updated_at,
        "enrollment_year": enrollment_year,
    }
    new_students = models.Students(**record_to_be_added)
    db.add(new_students)
    db.commit()
    db.refresh(new_students)
    students_inserted_record = new_students.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_inserted_record": students_inserted_record},
    }
    return res


async def put_students_id(db: Session, raw_data: schemas.PutStudentsId):
    id: int = raw_data.id
    student_id: str = raw_data.student_id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    email: str = raw_data.email
    major: str = raw_data.major
    enrollment_year: int = raw_data.enrollment_year
    status: str = raw_data.status
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.id == id))
    students_edited_record = query.first()

    if students_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "major": major,
            "status": status,
            "last_name": last_name,
            "created_at": created_at,
            "first_name": first_name,
            "is_deleted": is_deleted,
            "student_id": student_id,
            "updated_at": updated_at,
            "enrollment_year": enrollment_year,
        }.items():
            setattr(students_edited_record, key, value)

        db.commit()
        db.refresh(students_edited_record)

        students_edited_record = (
            students_edited_record.to_dict()
            if hasattr(students_edited_record, "to_dict")
            else vars(students_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_edited_record": students_edited_record},
    }
    return res


async def delete_enrollments_id(db: Session, id: int):

    query = db.query(models.Enrollments)
    query = query.filter(and_(models.Enrollments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        enrollments_deleted = record_to_delete.to_dict()
    else:
        enrollments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"enrollments_deleted": enrollments_deleted},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    role_id: int = raw_data.role_id
    username: str = raw_data.username
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    status: str = raw_data.status
    is_active: int = raw_data.is_active
    is_verified: int = raw_data.is_verified
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    record_to_be_added = {
        "email": email,
        "status": status,
        "role_id": role_id,
        "username": username,
        "is_active": is_active,
        "last_name": last_name,
        "created_at": created_at,
        "first_name": first_name,
        "is_deleted": is_deleted,
        "updated_at": updated_at,
        "is_verified": is_verified,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def delete_attendance_records_id(db: Session, id: int):

    query = db.query(models.AttendanceRecords)
    query = query.filter(and_(models.AttendanceRecords.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        attendance_records_deleted = record_to_delete.to_dict()
    else:
        attendance_records_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attendance_records_deleted": attendance_records_deleted},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_courses_id(db: Session, id: int):

    query = db.query(models.Courses)
    query = query.filter(and_(models.Courses.id == id))

    courses_one = query.first()

    courses_one = (
        (
            courses_one.to_dict()
            if hasattr(courses_one, "to_dict")
            else vars(courses_one)
        )
        if courses_one
        else courses_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_one": courses_one},
    }
    return res


async def post_courses(db: Session, raw_data: schemas.PostCourses):
    faculty_user_id: int = raw_data.faculty_user_id
    course_code: str = raw_data.course_code
    course_name: str = raw_data.course_name
    description: str = raw_data.description
    credits: float = raw_data.credits
    is_active: int = raw_data.is_active
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    record_to_be_added = {
        "credits": credits,
        "is_active": is_active,
        "created_at": created_at,
        "is_deleted": is_deleted,
        "updated_at": updated_at,
        "course_code": course_code,
        "course_name": course_name,
        "description": description,
        "faculty_user_id": faculty_user_id,
    }
    new_courses = models.Courses(**record_to_be_added)
    db.add(new_courses)
    db.commit()
    db.refresh(new_courses)
    courses_inserted_record = new_courses.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_inserted_record": courses_inserted_record},
    }
    return res


async def put_courses_id(db: Session, raw_data: schemas.PutCoursesId):
    id: int = raw_data.id
    faculty_user_id: int = raw_data.faculty_user_id
    course_code: str = raw_data.course_code
    course_name: str = raw_data.course_name
    description: str = raw_data.description
    credits: float = raw_data.credits
    is_active: int = raw_data.is_active
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    query = db.query(models.Courses)
    query = query.filter(and_(models.Courses.id == id))
    courses_edited_record = query.first()

    if courses_edited_record:
        for key, value in {
            "id": id,
            "credits": credits,
            "is_active": is_active,
            "created_at": created_at,
            "is_deleted": is_deleted,
            "updated_at": updated_at,
            "course_code": course_code,
            "course_name": course_name,
            "description": description,
            "faculty_user_id": faculty_user_id,
        }.items():
            setattr(courses_edited_record, key, value)

        db.commit()
        db.refresh(courses_edited_record)

        courses_edited_record = (
            courses_edited_record.to_dict()
            if hasattr(courses_edited_record, "to_dict")
            else vars(courses_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_edited_record": courses_edited_record},
    }
    return res


async def delete_roles_id(db: Session, id: int):

    query = db.query(models.Roles)
    query = query.filter(and_(models.Roles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        roles_deleted = record_to_delete.to_dict()
    else:
        roles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_deleted": roles_deleted},
    }
    return res


async def get_enrollments(db: Session):

    query = db.query(models.Enrollments)

    enrollments_all = query.all()
    enrollments_all = (
        [new_data.to_dict() for new_data in enrollments_all]
        if enrollments_all
        else enrollments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"enrollments_all": enrollments_all},
    }
    return res


async def delete_courses_id(db: Session, id: int):

    query = db.query(models.Courses)
    query = query.filter(and_(models.Courses.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        courses_deleted = record_to_delete.to_dict()
    else:
        courses_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_deleted": courses_deleted},
    }
    return res


async def get_attendance_records(db: Session):

    query = db.query(models.AttendanceRecords)

    attendance_records_all = query.all()
    attendance_records_all = (
        [new_data.to_dict() for new_data in attendance_records_all]
        if attendance_records_all
        else attendance_records_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attendance_records_all": attendance_records_all},
    }
    return res


async def put_attendance_sessions_id(
    db: Session, raw_data: schemas.PutAttendanceSessionsId
):
    id: int = raw_data.id
    course_id: int = raw_data.course_id
    session_date: datetime.date = raw_data.session_date
    start_time: str = raw_data.start_time
    end_time: str = raw_data.end_time
    session_type: str = raw_data.session_type
    topic_covered: str = raw_data.topic_covered
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    query = db.query(models.AttendanceSessions)
    query = query.filter(and_(models.AttendanceSessions.id == id))
    attendance_sessions_edited_record = query.first()

    if attendance_sessions_edited_record:
        for key, value in {
            "id": id,
            "end_time": end_time,
            "course_id": course_id,
            "created_at": created_at,
            "is_deleted": is_deleted,
            "start_time": start_time,
            "updated_at": updated_at,
            "session_date": session_date,
            "session_type": session_type,
            "topic_covered": topic_covered,
        }.items():
            setattr(attendance_sessions_edited_record, key, value)

        db.commit()
        db.refresh(attendance_sessions_edited_record)

        attendance_sessions_edited_record = (
            attendance_sessions_edited_record.to_dict()
            if hasattr(attendance_sessions_edited_record, "to_dict")
            else vars(attendance_sessions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "attendance_sessions_edited_record": attendance_sessions_edited_record
        },
    }
    return res


async def delete_attendance_sessions_id(db: Session, id: int):

    query = db.query(models.AttendanceSessions)
    query = query.filter(and_(models.AttendanceSessions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        attendance_sessions_deleted = record_to_delete.to_dict()
    else:
        attendance_sessions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attendance_sessions_deleted": attendance_sessions_deleted},
    }
    return res


async def post_attendance_sessions(
    db: Session, raw_data: schemas.PostAttendanceSessions
):
    course_id: int = raw_data.course_id
    session_date: str = raw_data.session_date
    start_time: str = raw_data.start_time
    end_time: str = raw_data.end_time
    session_type: str = raw_data.session_type
    topic_covered: str = raw_data.topic_covered
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    record_to_be_added = {
        "end_time": end_time,
        "course_id": course_id,
        "created_at": created_at,
        "is_deleted": is_deleted,
        "start_time": start_time,
        "updated_at": updated_at,
        "session_date": session_date,
        "session_type": session_type,
        "topic_covered": topic_covered,
    }
    new_attendance_sessions = models.AttendanceSessions(**record_to_be_added)
    db.add(new_attendance_sessions)
    db.commit()
    db.refresh(new_attendance_sessions)
    attendance_sessions_inserted_record = new_attendance_sessions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "attendance_sessions_inserted_record": attendance_sessions_inserted_record
        },
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def delete_students_id(db: Session, id: int):

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        students_deleted = record_to_delete.to_dict()
    else:
        students_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_deleted": students_deleted},
    }
    return res


async def get_courses(db: Session):

    query = db.query(models.Courses)

    courses_all = query.all()
    courses_all = (
        [new_data.to_dict() for new_data in courses_all] if courses_all else courses_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_all": courses_all},
    }
    return res


async def get_attendance_sessions(db: Session):

    query = db.query(models.AttendanceSessions)

    attendance_sessions_all = query.all()
    attendance_sessions_all = (
        [new_data.to_dict() for new_data in attendance_sessions_all]
        if attendance_sessions_all
        else attendance_sessions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attendance_sessions_all": attendance_sessions_all},
    }
    return res


async def get_students(db: Session):

    query = db.query(models.Students)

    students_all = query.all()
    students_all = (
        [new_data.to_dict() for new_data in students_all]
        if students_all
        else students_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_all": students_all},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    role_id: int = raw_data.role_id
    username: str = raw_data.username
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    status: str = raw_data.status
    is_active: int = raw_data.is_active
    is_verified: int = raw_data.is_verified
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "status": status,
            "role_id": role_id,
            "username": username,
            "is_active": is_active,
            "last_name": last_name,
            "created_at": created_at,
            "first_name": first_name,
            "is_deleted": is_deleted,
            "updated_at": updated_at,
            "is_verified": is_verified,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def put_roles_id(db: Session, raw_data: schemas.PutRolesId):
    id: int = raw_data.id
    role_name: str = raw_data.role_name
    description: str = raw_data.description
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    query = db.query(models.Roles)
    query = query.filter(and_(models.Roles.id == id))
    roles_edited_record = query.first()

    if roles_edited_record:
        for key, value in {
            "id": id,
            "role_name": role_name,
            "created_at": created_at,
            "is_deleted": is_deleted,
            "updated_at": updated_at,
            "description": description,
        }.items():
            setattr(roles_edited_record, key, value)

        db.commit()
        db.refresh(roles_edited_record)

        roles_edited_record = (
            roles_edited_record.to_dict()
            if hasattr(roles_edited_record, "to_dict")
            else vars(roles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_edited_record": roles_edited_record},
    }
    return res
