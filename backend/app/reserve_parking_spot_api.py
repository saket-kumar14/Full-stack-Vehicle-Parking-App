from flask_restful import Resource
from flask import request
from flask_jwt_extended import get_jwt, get_jwt_identity, jwt_required
import datetime

from app.models import db, User,ParkingSpot, ReserveParkingSpot
from config import cache
from app.task import data_export

class ReserveParkingSpotApi(Resource):
    @jwt_required()
    #@cache.cached(timeout=60)
    def get(self):
        user_id = get_jwt_identity()

        reservations = ReserveParkingSpot.query.filter_by(user_id=user_id).all()

        reserve_spot_json = []
        for reservation in reservations:
            reserve_spot_json.append(reservation.convert_to_json())
        
        return reserve_spot_json, 200

    @jwt_required()
    def post(self):
        data = request.get_json()

        user_id = get_jwt_identity()
        spot_id = data.get('spot_id')
        vehicle_number = data.get('vehicle_number')

        if not vehicle_number:
            return {'message': 'Vehicle number is required'}, 400
        
        spot = ParkingSpot.query.get(spot_id)
        if not spot:
            return {'message': 'Parking spot not found'}, 404
        
        if spot.status != 'A':
            return {'message': 'Parking spot is not available'}, 400
        
        
        reservation = ReserveParkingSpot(parking_timestamp=None,
                                         leaving_timestamp=None,
                                         parking_cost=0,
                                         vehicle_number=vehicle_number,
                                         spot_id=spot_id,
                                         user_id=user_id)

        db.session.add(reservation)
        db.session.commit()

        return {'message': 'Parking spot reserved successfully'}, 200
    
    @jwt_required()
    def patch(self, reservation_id):
        data = request.get_json()

        reservation = ReserveParkingSpot.query.get(reservation_id)
        if not reservation :
            return {"message": "Reservation not found"}, 404

        spot = reservation.spot
        if not spot:
            return {"message": "Parking spot not found"}, 404

        status = data.get("status")

        if status == "O": 
            if reservation.parking_timestamp:
                return {"message": "Parking is already occupied"}, 400

            reservation.parking_timestamp = datetime.datetime.utcnow()
            spot.status = "O"

        elif status == "A": 
            if reservation.leaving_timestamp:
                return {"message": "Parking is already released"}, 400
            if not reservation.parking_timestamp:
                return {"message": "Cannot release parking before occupying"}, 400

            reservation.leaving_timestamp = datetime.datetime.utcnow()
            spot.status = "A"

            duration = reservation.leaving_timestamp - reservation.parking_timestamp
            hours = max(int(duration.total_seconds() // 3600), 1)
            per_12hrs = (hours + 11) // 12
            print(per_12hrs, duration)
            reservation.parking_cost = per_12hrs * reservation.spot.lot.price


        else:
            return {"message": "Invalid status provided"}, 400

        db.session.commit()
        return {"message": "Reservation updated successfully"}, 200




    @jwt_required()
    def delete(self, reservation_id):
        reservation = ReserveParkingSpot.query.get(reservation_id)
        if not reservation:
            return {'message' : 'Reservation not found'}, 404
          

        try:
            spot = ParkingSpot.query.get(reservation.spot_id)
            spot.status = 'A'
            db.session.delete(reservation)
            db.session.commit()
            return {'message': 'Reservation deleted successfully'}, 200
        
        except Exception as e:
            return {'message': 'Error while deleting reservation' + str(e)}, 500
        

class ExportDataAPI(Resource):
    @jwt_required()
    def get(self):
        user_id = get_jwt_identity()
        reservations = ReserveParkingSpot.query.filter_by(user_id=user_id).all()
        customer = User.query.filter_by(id=user_id).first()
        if customer:
            reservation_history = []
            for reservation in reservations:
                reservation_history.append({
                    'parking_timestamp': reservation.parking_timestamp,
                    'leaving_timestamp': reservation.leaving_timestamp,
                    'parking_cost': reservation.parking_cost,
                    'vehicle_number': reservation.vehicle_number,
                    'spot_id': reservation.spot_id,
                    'lot_id': reservation.spot.lot_id
                })
            data_export(reservation_history, customer.email)
            return {"message": "your data export task has been initiated, please check your inbox."}, 200
        