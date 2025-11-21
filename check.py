from models import db, Buyer
from app import app

with app.app_context():
    buyers = Buyer.query.all()
    for buyer in buyers:
        print(f"ID: {buyer.id}, Name: {buyer.name}, Mobile: {buyer.mobile_number}")
