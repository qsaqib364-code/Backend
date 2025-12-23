from src.db import db
from src.extension import  bcrypt

class Teacher(db.Model):
    __tablename__='teacher'
    id=db.Column(db.Integer,primary_key=True)
    name=db.Column(db.String(50),nullable=False)
    email=db.Column(db.String(50),nullable=False)
    password=db.Column(db.String(255),nullable=False)
    admin_id=db.Column(db.Integer,db.ForeignKey('admin.id'),nullable=False)

    def set_password(self,password):
        self.password=bcrypt.generate_password_hash(password).decode('utf-8')

    def check_password(self,password):
        return bcrypt.check_password_hash(self.password,password)
