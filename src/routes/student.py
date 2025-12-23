from flask import Blueprint,request,jsonify
from src.models.student import Student
from src.db import db
from flask_jwt_extended import jwt_required,get_jwt_identity
from src.schema.student_schema import LoginSchema

student_bp=Blueprint('student',__name__)

@student_bp.route('/student_register', methods=['POST'])
@jwt_required()
def student_register():

    data=request.get_json()

    name=data.get('name')
    email=data.get('email')
    password=data.get('password')
    admin_id=data.get('admin_id')

    identity=get_jwt_identity()

    if not name or not email or not password or not admin_id:
        return jsonify({
            "message":"Name,email,password are required "
        })
    
    student=Student.query.filter_by(email=email).first()
    if student:
        return jsonify({
            "message":"student is already exist"
        })
    student=Student(name=name,email=email,admin_id=admin_id)

    student.set_password(password)

    db.session.add(student)
    db.session.commit()

    return jsonify({
        "message":"register successfully"
    })


@student_bp.route('/show_student', methods=['GET'])
@jwt_required()
def show_student():

    student=Student.query.all()
    student_list=[]
    for std in student:
        student={
            "id": std.id,
            "name": std.name,
            "email": std.email,
            "password": std.password,
            "admin_id": std.admin_id
        }
        student_list.append(student)

    return jsonify({
            "message":"show student successfully",
            "student":student_list
        })


@student_bp.route('/update_student/<int:id>', methods=['PUT'])
@jwt_required()
def update_student(id):

    data=request.get_json()

    name=data.get('name')
    email=data.get('email')
    password=data.get('password')
    admin_id=data.get('admin_id')

    update_student=Student.query.get(id)
    if not update_student:
        return jsonify({
            "message":"student is not found"
        })
    
    update_student.name=name
    update_student.email=email
    update_student.set_password(password)
    update_student.admin_id=admin_id

    db.session.commit()

    return jsonify({
        "message":"update student successfully"
    })


@student_bp.route('/delete_student/<int:id>', methods=['DELETE'])
@jwt_required()

def dalete_student(id):
    delete_student=Student.query.get(id)
    if not delete_student:
        return jsonify({
            "message":"student are not found"
        })
    db.session.delete(delete_student)
    db.session.commit()
    return jsonify({
        "message":"delete student successfully"
    })
    





