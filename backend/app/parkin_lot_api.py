from flask import request
from flask_restful import Resource
from flask_jwt_extended import get_jwt, get_jwt_identity, jwt_required
from flask_caching import Cache

from app.models import db, ParkingLot, ParkingSpot
from config import cache

class ParkingLotApi(Resource):
    @jwt_required()
    #@cache.cached(timeout=60)
    def get(self, parking_lot_id=None):
        if parking_lot_id is None:
            parking_lot = ParkingLot.query.all()
            parking_lot_json = []
            for lot in parking_lot:
                parking_lot_json.append(lot.convert_to_json())
            return parking_lot_json, 200
        else:
            lot = ParkingLot.query.get(parking_lot_id)
            if not lot:
                return {'message': 'Parking lot not found'}, 404

            return lot.convert_to_json(), 200

        # parking_lot = ParkingLot.query.all()
        # print(parking_lot)

        # parking_lot_json = []
        # for lot in parking_lot:
        #     parking_lot_json.append(lot.convert_to_json())

        # return parking_lot_json, 200
    
    @jwt_required()
    def post(self):
        identity = get_jwt_identity()  # string, e.g. "1" , optional, if I need user id
        role = get_jwt()["role"]       # access the 'role' from additional claims

        if role != 'admin':
            return {'message': 'Unauthorized Access'}, 401
            
        data = request.get_json()
        if not (data.get('prime_location_name') and data.get('address') and data.get('pincode') 
                and data.get('capacity') and data.get('price')):
            return {'message': 'All fields are required'}, 400
        
        if len(data.get('address').strip()) > 100 or len(data.get('address').strip()) < 3:
            return {'message': 'Name and address must be between 3-100 characters'}, 400
        
        address = ParkingLot.query.filter_by(address=data.get('address').strip()).first()
        if address:
            return {'message': 'Parking Lot at same address already exists'}, 400
        
        new_lot = ParkingLot(prime_location_name=data.get('prime_location_name').strip(),
                            address=data.get('address').strip(), pincode=data.get('pincode'),
                            capacity=data.get('capacity'), price=data.get('price'))
        db.session.add(new_lot)
        db.session.commit()

        #creating parking spots along with parking lot

        for _ in range(1, new_lot.capacity + 1):
            spot = ParkingSpot(lot_id = new_lot.id,)
            db.session.add(spot)
            
        db.session.commit()

        return {'message': 'Parking lot created successfully'}, 201
        
    @jwt_required()
    def put(self, parking_lot_id):    
        role = get_jwt().get("role")         

        if role != 'admin':
            return {'message': 'Unauthorized Access'}, 401
        
        data = request.get_json()
        if not (data.get('prime_location_name') and data.get('address') and data.get('pincode') 
                and data.get('capacity') and data.get('price')):
            return {'message': 'All fields are required'}, 400
        
        if len(data.get('address').strip()) > 100 or len(data.get('address').strip()) < 3:
            return {'message': 'Name and address must be between 3-100 characters'}, 400
        
        lot = ParkingLot.query.get(parking_lot_id)
        if not lot:
            return {'message': 'Parking lot not found'}, 404
        
        try:
            lot.prime_location_name = data.get('prime_location_name').strip()
            lot.address = data.get('address').strip()
            lot.pincode = data.get('pincode')
            new_capacity = int(data.get('capacity'))
            lot.price = data.get('price')

            # managing spots after editing capacity
            current_spots =len(lot.spots)

            if new_capacity > current_spots:
                for _ in range(new_capacity - current_spots):
                    new_spot = ParkingSpot(lot_id = lot.id)
                    db.session.add(new_spot)
                    
            elif new_capacity < current_spots:
                spots_to_delete = ParkingSpot.query.filter_by(lot_id=lot.id)\
                                                .order_by(ParkingSpot.id.desc())\
                                                .limit(current_spots - new_capacity)\
                                                .all()
                for spot in spots_to_delete:
                    db.session.delete(spot)
            
            lot.capacity = new_capacity
            
            db.session.commit()
            
            return {'message': 'Parking lot updated successfully'}, 200
        
        except Exception as e:
            return {'message': 'Error updating parking lot: ' + str(e)}, 500
    
    @jwt_required()
    def delete(self, parking_lot_id):
        role = get_jwt().get("role")
        if role != 'admin':
            return {'message': 'Unauthorized Access'}, 401
        
        lot = ParkingLot.query.get(parking_lot_id)
        if not lot:
            return {'message': 'Parking lot not found'}, 404
        
        occupied_spots = ParkingSpot.query.filter_by(lot_id=lot.id, status='O').first()
        if occupied_spots:
            return {'message': 'Cannot delete a parking lot with occupied spots'}, 400
        
        try:
            db.session.delete(lot)
            db.session.commit()
            
            return {'message': 'Parking lot deleted successfully'}, 200 
        
        except Exception as e:
            return {'message': 'Error while deleting parking lot' + str(e)}, 500