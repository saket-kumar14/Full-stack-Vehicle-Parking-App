from flask import request
from flask_restful import Resource
from flask_jwt_extended import get_jwt_identity, create_access_token, jwt_required, get_jwt

from .models import db, User  



#API for login   
class LoginAPI(Resource):
    def post(self):
        data = request.get_json()
        if not data.get('email') or not data.get('password'):
            return {'message': 'Email and password are required'}, 400

        user = User.query.filter_by(email=data.get('email')).first()
        if not user:
            return {'message': 'User not found'}, 404

        if user.password != data.get('password'):
            return {'message': 'Invalid password'}, 401
        
        token = create_access_token(identity= str(user.id), additional_claims={"role": user.role})
        #token = create_access_token({'role': user.role, 'user_id': user.id})
        
        return {'message': 'user logged in successfully',
                'token': token,
                'user_name': user.name,
                'role': user.role
                }, 200

#API for signup
class SignupAPI(Resource):
    def post(self):
        data = request.get_json()
        if not (data.get('name') and data.get('email') and data.get('password')) :
            return {'message': 'Name, email and password are required'}, 400

        if len(data.get('name').strip()) > 30 or len(data.get('name').strip()) < 3:
            return {'message': 'Name must be between 3-30 characters'}, 400
        
        if len(data.get('email').strip()) > 100 or "@" not in data.get('email'):
            return {'message': 'Email is not valid'}, 400
        
        if len(data.get('password').strip()) > 30 or len(data.get('password').strip()) < 5:
            return {'message': 'Password must be between 5-30 characters'}, 400
        
        user = User.query.filter_by(email=data.get('email')).first()
        if user:
            return {'message': 'User already exists'}, 400
        
        new_user = User(name=data.get('name').strip(), email=data.get('email').strip(), 
                        password=data.get('password').strip(), role=data.get('role'))
        
        db.session.add(new_user)
        db.session.commit()
        return {'message': 'User created successfully'}, 201
    
#api to get all users
class UserDataAPI(Resource):
    @jwt_required()
    def get(self):
        role = get_jwt().get("role")

        if role != 'admin':
            return {'message': 'Unauthorized Access'}, 401
        
        users = User.query.filter_by(role='user').all()

        user_json = []
        for user in users:
            user_json.append(user.convert_to_json())

        return user_json, 200 