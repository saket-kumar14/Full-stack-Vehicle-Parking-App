from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()


#user, admin, Parking lot,Parking spot, reserve parking spot
class User(db.Model):
    __tablename__ = 'user'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(120), nullable=False)
    role = db.Column(db.String(80), nullable=False, default='user')

    reservations = db.relationship("ReserveParkingSpot", back_populates="user")

    def __repr__(self):
        return f'<User {self.name!r}>'
    
    def convert_to_json(self):
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'role': self.role
        }

class ParkingLot(db.Model):
    __tablename__ = 'parking_lot'
    id = db.Column(db.Integer, primary_key=True)
    prime_location_name = db.Column(db.String(80), nullable=False)
    address = db.Column(db.String(120), nullable=False)
    pincode = db.Column(db.Integer, nullable=False)
    capacity = db.Column(db.Integer, nullable=False)
    price = db.Column(db.Integer, nullable=False)

    spots = db.relationship("ParkingSpot", back_populates="lot", cascade="all, delete-orphan")

    def __repr__(self):
        return f'<ParkingLot {self.prime_location_name!r}>'
    
    def convert_to_json(self):
        return {
            'id': self.id,
            'prime_location_name': self.prime_location_name,
            'address': self.address,
            'pincode': self.pincode,
            'capacity': self.capacity,
            'price': self.price
        }

class ParkingSpot(db.Model):
    __tablename__ = 'parking_spot'
    id = db.Column(db.Integer, primary_key=True)
    status = db.Column(db.String(80), nullable=False, default='A')
    lot_id = db.Column(db.Integer, db.ForeignKey('parking_lot.id'), nullable=False)

    lot = db.relationship("ParkingLot", back_populates="spots")
    reservation = db.relationship("ReserveParkingSpot", back_populates="spot", uselist=False, cascade="all, delete-orphan")

    def convert_to_json(self):
        return {
            'id': self.id,
            'status': self.status,
            'lot_id': self.lot_id,
            'name': self.reservation.user.name if self.reservation else None,
            'vehicle_number': self.reservation.vehicle_number if self.reservation else None, 
            'parking_timestamp': self.reservation.parking_timestamp.isoformat() if self.reservation and self.reservation.parking_timestamp else None,
            'leaving_timestamp': self.reservation.leaving_timestamp.isoformat() if self.reservation and self.reservation.leaving_timestamp else None,
            'parking_cost': self.reservation.parking_cost if self.reservation else None
        }

class ReserveParkingSpot(db.Model):
    __tablename__ = 'reserve_parking_spot'
    id = db.Column(db.Integer, primary_key=True)
    parking_timestamp = db.Column(db.DateTime, nullable=True)
    leaving_timestamp = db.Column(db.DateTime, nullable=True)
    parking_cost = db.Column(db.Integer, nullable=False)
    vehicle_number = db.Column(db.String(80), nullable=False)
    spot_id = db.Column(db.Integer, db.ForeignKey('parking_spot.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)

    user = db.relationship("User", back_populates="reservations")
    spot = db.relationship("ParkingSpot", back_populates="reservation")

    def convert_to_json(self):
        return {
            'id': self.id,
            'spot_id': self.spot_id,
            'user_id': self.user_id,
            'lot_id': self.spot.lot_id if self.spot else None,
            'parking_timestamp': self.parking_timestamp.isoformat() if self.parking_timestamp else None,
            'leaving_timestamp': self.leaving_timestamp.isoformat() if self.leaving_timestamp else None,
            'parking_cost': self.parking_cost,
            'vehicle_number': self.vehicle_number,
            'status': self.spot.status      
        }