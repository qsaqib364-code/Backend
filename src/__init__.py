from flask import Flask 
from src.db import db
from  src.extension import jwt,bcrypt
from flask_cors import CORS

from src.models.admin import Admin 
from src.models.student import Student 
from src.models.teacher import Teacher 
from src.models.attandence import Attendance


from src.routes.auth import auth_bp
from src.routes.student import student_bp
from src.routes.teacher import teacher_bp
from src.routes.attandence import attendance_bp


def create_app():
    app=Flask(__name__)
    CORS(app,resources={r"/api/*":{"origins":"*"}},
         allow_headers="*",
         methods=["GET","POST","PUT","DELETE"],
         supports_credentials=True)
         

    app.register_blueprint(auth_bp, url_prefix='/api')
    app.register_blueprint(student_bp, url_prefix='/api')
    app.register_blueprint(teacher_bp, url_prefix='/api')
    app.register_blueprint(attendance_bp, url_prefix='/api')
    app.config['JWT_SECRET_KEY']='iamsaqib'
    app.config['SQLALCHEMY_DATABASE_URI']="mysql+pymysql://root:@localhost/kust_cms"

    db.init_app(app)
    bcrypt.init_app(app)
    jwt.init_app(app)
    with app.app_context():
         db.create_all()
     

    
    return app
