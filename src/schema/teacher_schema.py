from marshmallow import Schema,fields,validate

class LoginSchema(Schema):
    name=fields.String(required=True)
    password=fields.String(required=True,validate=validate.Length(min=2,max=20))
    email=fields.String(required=True)
    admin_id=fields.Integer(required=True)
    
                           