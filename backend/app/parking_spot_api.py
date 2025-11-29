from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt

from app.models import ParkingLot, ParkingSpot
from config import cache

class ParkingSpotApi(Resource):
    @jwt_required()
    #@cache.cached(timeout=60)
    def get(self, parking_lot_id):
        lot = ParkingLot.query.get(parking_lot_id)
        if not lot:
            return {'message': 'Parking lot not found'}, 404

        spots = ParkingSpot.query.filter_by(lot_id=lot.id).all()

        return [spot.convert_to_json() for spot in spots], 200
