from flask_restful import Resource
import time
from config import cache
from flask_jwt_extended import jwt_required, get_jwt, get_jwt_identity

from .models import ParkingLot, ReserveParkingSpot

"""class WelcomeAPI(Resource):
    def get(self):
        return {'message': 'Hello, World!'}, 200
    def post(self):
        data = request.get_json()
        print(request)
        print(data)
        msg = f'Hello! {data.get("name")}!'
        return {'message': msg}, 200"""

"""@app.route('/test_cache')
@cache.cached(timeout=10)
def test_cache():
    time.sleep(10)
    return {'message': 'Test working'}, 200"""


class ParkingSummaryAPI(Resource):
    @jwt_required()
    def get(self):
        role = get_jwt().get("role")
        if role != 'admin':
            return {"message": "Unauthorized"}, 401

        summary = []
        lots = ParkingLot.query.all()
        for lot in lots:
            total_spots = len(lot.spots)
            occupied = len([s for s in lot.spots if s.status == 'O'])
            available = total_spots - occupied
            summary.append({
                "lot_id": lot.id,
                "location": lot.prime_location_name,
                "total": total_spots,
                "occupied": occupied,
                "available": available
            })
        return summary, 200
    
class UserSummaryAPI(Resource):
    @jwt_required()
    def get(self):
        user_id = get_jwt_identity()

        reservations = ReserveParkingSpot.query.filter_by(user_id=user_id).all()

        data = {
            "usage_per_day": {},
            "cost_per_day": {}
        }

        for res in reservations:
            if res.parking_timestamp:
                date = res.parking_timestamp.date().isoformat()
                data["usage_per_day"][date] = data["usage_per_day"].get(date, 0) + 1
                data["cost_per_day"][date] = data["cost_per_day"].get(date, 0) + (res.parking_cost or 0)

        return data, 200


