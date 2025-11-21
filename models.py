from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

# Farmer Table
class Farmer(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    mobile_number = db.Column(db.String(20), unique=True, nullable=False)
    farm_name = db.Column(db.String(100), nullable=False)
    otp = db.Column(db.String(6), nullable=True)

    crops = db.relationship('Crop', backref='farmer', lazy=True)

# Buyer Table
class Buyer(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    mobile_number = db.Column(db.String(20), unique=True, nullable=False)
    otp = db.Column(db.String(6), nullable=True)

    orders = db.relationship('Order', backref='buyer', lazy=True)

# Crop Table
class Crop(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    farmer_id = db.Column(db.Integer, db.ForeignKey('farmer.id'), nullable=False)
    crop_name = db.Column(db.String(100), nullable=False)
    quantity = db.Column(db.Integer, nullable=False)
    price = db.Column(db.Float, nullable=False)

    orders = db.relationship('Order', backref='crop', lazy=True)

# Order Table
class Order(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    buyer_id = db.Column(db.Integer, db.ForeignKey('buyer.id'), nullable=False)
    crop_id = db.Column(db.Integer, db.ForeignKey('crop.id'), nullable=False)
    quantity = db.Column(db.Integer, nullable=False)
    total_price = db.Column(db.Float, nullable=False)
