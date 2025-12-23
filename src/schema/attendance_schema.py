from marshmallow import Schema,fields,validate

class LoginSchema(Schema):
    date=fields.Date(required=True)
    status=fields.String(required=True,validate=validate.Length(min=2,max=20))
    admin_id=fields.Integer(required=True)
    student_id=fields.Integer(required=True)
    teacher_id=fields.Integer(required=True)