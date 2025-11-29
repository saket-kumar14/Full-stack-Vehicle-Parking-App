from flask import Flask
import os
from datetime import timedelta
from flask_restful import Api
from flask_jwt_extended import JWTManager
import time

from config import Config, cache
from app.models import db,User

from app.auth_api import LoginAPI, SignupAPI, UserDataAPI
from app.parkin_lot_api import ParkingLotApi
from app.parking_spot_api import ParkingSpotApi
from app.reserve_parking_spot_api import ReserveParkingSpotApi, ExportDataAPI
from app.api import ParkingSummaryAPI, UserSummaryAPI


from app.worker import celery
from app.task import *

base_dir = os.path.abspath(os.path.dirname(__file__))

app = Flask(__name__)
app.config.from_object(Config)

celery.conf.update(
    broker_url='redis://localhost:6379/0',
    result_backend='redis://localhost:6379/0',
    timezone='Asia/Kolkata'
)


db.init_app(app)
cache.init_app(app)
#celery.init_app(app)

api = Api(app)
jwt = JWTManager(app)

app.app_context().push()

def add_admin():
    admin = User.query.filter_by(role='admin').first()
    if admin is None:
        admin = User(name='Admin', email='admin@main.com', password='admin123', role='admin')
        db.session.add(admin)
        db.session.commit()
        return "Admin added"
    
@app.route('/test_cache')
@cache.cached(timeout=10)
def test_cache():
    time.sleep(10)
    return {'message': 'Test working'}, 200

#api endpoints
  
#api.add_resource(WelcomeAPI, '/api/welcome')
api.add_resource(LoginAPI, '/api/login')
api.add_resource(SignupAPI, '/api/signup')
api.add_resource(UserDataAPI, '/api/users')
api.add_resource(ParkingLotApi, '/api/parking_lot', '/api/parking_lot/<int:parking_lot_id>')
api.add_resource(ParkingSpotApi, '/api/parking_lot/<int:parking_lot_id>/spots')
api.add_resource(ReserveParkingSpotApi, '/api/reservation', '/api/reservation/<int:reservation_id>')
api.add_resource(ExportDataAPI, '/api/reservation/export')
api.add_resource(ParkingSummaryAPI, '/api/parking_summary')
api.add_resource(UserSummaryAPI, '/api/user_summary')




if __name__ == "__main__":
    db.create_all()
    add_admin()
    app.run(debug=True) 