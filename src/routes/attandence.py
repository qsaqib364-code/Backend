from flask import Blueprint,request,jsonify
from src.models.attandence import Attendance
from src.db import db 
from datetime import datetime
from src.schema.attendance_schema import LoginSchema

attendance_bp=Blueprint('attendance',__name__)

@attendance_bp.route('/attendance', methods=['POST'])
def attendance():

    data = request.get_json()

    date_str = data.get('date')  
    status = data.get('status')
    admin_id = data.get('admin_id')
    student_id = data.get('student_id')
    teacher_id = data.get('teacher_id')

    if not date_str or not status or not admin_id or not student_id or not teacher_id:
        return jsonify({"message": "fill all the fields"})

    attendance_date = datetime.strptime(date_str, "%Y-%m-%d").date()

    attendance = Attendance(
        date=attendance_date,
        status=status,
        admin_id=admin_id,
        student_id=student_id,
        teacher_id=teacher_id
    )

    db.session.add(attendance)
    db.session.commit()

    return jsonify({"message": "attendance added successfully"})
@attendance_bp.route('/attandence_show', methods=['GET'])

def attandence_show():
    
    attendance=Attendance.query.all()
    attendance_list=[]
    for att in attendance:
        attendacne={
            "id": att.id,
            "date": att.date.strftime("%Y-%m-%d") if att.date else None,
            "status": att.status,
            "admin_id": att.admin_id,
            "student_id": att.student_id,
            "teacher_id": att.teacher_id
        }
        attendance_list.append(attendacne)

    return jsonify({
        "message":"show attandence successfully",
        "attandence":attendance_list
    })

    
@attendance_bp.route('/attandence_update/<int:id>', methods=['PUT'])

def attandence_update(id):

    attendance_update=Attendance.query.get(id)
    if not attendance_update:
        return jsonify({
            "message":"attandence are not found"
        })
    
    data=request.get_json()
    
    attendance_update.date=data.get('date')
    attendance_update.status=data.get('status')
    attendance_update.admin_id=data.get('admin_id')
    attendance_update.student_id=data.get('student_id')
    attendance_update.teacher_id=data.get('teacher_id')

    return jsonify({
        "message":"attandence update successfully"
    })


@attendance_bp.route('/attendance_delete/<int:id>', methods=['DELETE'])

def attendance_delete(id):
    attendance=Attendance.query.get(id)
    if not attendance:
        return jsonify({
            "message":"attandence are not found"
        })
    
    db.session.delete(attendance)
    db.session.commit()

    return jsonify({
        "message":"attandence delete successfully"
    })




    




 

