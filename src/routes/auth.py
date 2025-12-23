from flask  import Blueprint,request,jsonify
from src.models.admin import Admin
from src.db import db 

from flask_jwt_extended import create_access_token
from src.schema.auth_schema import LoginSchema

auth_bp=Blueprint('auth',__name__)

@auth_bp.route('/admin_login', methods=['POST'])
def adminn_login():
    data=request.get_json()
    email=data.get('email')
    password=data.get('password')

    if not email or not password:
        return jsonify ({
            "message":"Email and password are required"
        })

    admin=Admin.query.filter_by(email=email).first()
    if not admin or not admin.check_password(password):
        return jsonify({
            "message":"invalid email or message"
        })
    
    token=create_access_token(identity=str({"id":admin.id}))
    return jsonify({
        "message":"Login successfully",
        "token":token
    })


@auth_bp.route('/admin_register', methods=['POST'])
def register():
    data=request.get_json()
    name=data.get('name')
    email=data.get('email')
    password=data.get('password')

    if not name or not email or not password:
        return jsonify({
            "message":"Name,email,or password are required"
        })
    admin=Admin.query.filter_by(email=email).first()
    if admin:
        return jsonify({
            "message": "admin already exist in this email"
        })
    admin=Admin(name=name,email=email)
    admin.set_password(password)
    db.session.add(admin)
    db.session.commit()


    return jsonify({

      "message": "register successfully"
      
    })

