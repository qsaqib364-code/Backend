from flask import Blueprint,request,jsonify
from src.models.teacher import Teacher
from src.db import db
from flask_jwt_extended import jwt_required,get_jwt_identity
from src.schema.teacher_schema import  LoginSchema

teacher_bp=Blueprint('teacher',__name__)

@teacher_bp.route('/teacher_register', methods=['POST'])
@jwt_required()
def teacher_register():

    data=request.get_json()

    name=data.get('name')
    email=data.get('email')
    password=data.get('password')
    admin_id=data.get('admin_id')

    identity=get_jwt_identity()

    if not name or not email or not password or not admin_id:
        return jsonify({
            "message":"fill all the fileds"
        })
    teacher=Teacher.query.filter_by(email=email).first()
    if teacher:
        return jsonify({
            "message":"this teacher email is already exist"
        })
    teacher=Teacher(name=name,email=email,admin_id=admin_id)
    teacher.set_password(password)
    db.session.add(teacher)
    db.session.commit()

    return jsonify({
        "message":"teacher  add successfully"
    })

"""
@teacher_bp.route('/show_student', methods=['GET'])
@jwt_required()

def show_student():
    identity=get_jwt_identity()
    teacher=Teacher.query.filter_by(id=identity).first()
    if  not teacher:
        return jsonify({
            "message":"teacher is not  found"
        })
    teacher=Teacher.query.get(identity)
    teacher_list=[]
    for tch in teacher:
        teacher={
            "name":tch.name,
            "email":tch.email,
            "password":tch.password,
            "admin_id":tch.admin_id
        }
        teacher_list.append(teacher)
        return jsonify({
            "message":"show teacher successfully",
            "teacher":teacher_list
        })

        """
@teacher_bp.route('/profile', methods=['GET'])
@jwt_required()
def teacher_profile():
    teacher_id = get_jwt_identity()

    teacher = Teacher.query.get(teacher_id)
    if not teacher:
        return jsonify({"message": "Teacher not found"}), 404

    return jsonify({
        "message": "Teacher profile fetched successfully",
        "teacher": {
            "id": teacher.id,
            "name": teacher.name,
            "email": teacher.email,
            "admin_id": teacher.admin_id
        }
    }), 200

@teacher_bp.route('/show_teacher', methods=['GET'])
# @jwt_required()
def show_teacher():

    teacher=Teacher.query.all()
    teacher_list=[]
    for tch in teacher:
        teacher={
            "id": tch.id,
            "name": tch.name,
            "email": tch.email,
            "password": tch.password,
            "admin_id": tch.admin_id
        }
        teacher_list.append(teacher)

    return jsonify({
            "message":"show student successfully",
            "teacher":teacher_list
        })



    
@teacher_bp.route('/update_teacher/<int:id>', methods=['PUT'])
@jwt_required()
def update_teacher(id):
    data=request.get_json()
    name=data.get('name')
    email=data.get('email')
    password=data.get('password')
    admin_id=data.get('admin_id')

    updata_teacher=Teacher.query.get(id)
    if not updata_teacher:
        return jsonify({
            "message":"teacher is not found"
        })
    
    updata_teacher.name=name
    updata_teacher.email=email
    updata_teacher.set_password(password)
    updata_teacher.admin_id=admin_id

    db.session.commit()
    return jsonify({
        "message":"update teacher successfully"
    })

@teacher_bp.route('/delete_teacher/<int:id>', methods=['DELETE'])
@jwt_required()

def delete_teacher(id):
    delete_teacher=Teacher.query.get(id)
    if not delete_teacher:
        return jsonify({
            "message":"teacher is not found"
        })
    db.session.delete(delete_teacher)
    db.session.commit()

    return jsonify({
        "message":"delete teacher successfully"
    })

    


    
    
        




