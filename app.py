import random
from flask import session
from flask import Flask, render_template, request, redirect, url_for
from models import db, Farmer
from models import Buyer

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'farmsecret'

db.init_app(app)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/register_buyer', methods=['GET', 'POST'])
def register_buyer():
    if request.method == 'POST':
        name = request.form['name']
        mobile_number = request.form['mobile_number']

        buyer = Buyer(name=name, mobile_number=mobile_number)
        db.session.add(buyer)
        db.session.commit()

        return redirect(url_for('index'))

    return render_template('register_buyer.html')


# Farmer registration route
@app.route('/register_farmer', methods=['GET', 'POST'])
def register_farmer():
    if request.method == 'POST':
        name = request.form['name']
        mobile_number = request.form['mobile_number']
        farm_name = request.form['farm_name']

        farmer = Farmer(name=name, mobile_number=mobile_number, farm_name=farm_name)
        db.session.add(farmer)
        db.session.commit()

        return redirect(url_for('index'))

    return render_template('register_farmer.html')

@app.route('/buyer_dashboard')
def buyer_dashboard():
    buyers = Buyer.query.all()
    return render_template('buyer_dashboard.html', buyers=buyers)

@app.route('/farmer_dashboard')
def farmer_dashboard():
    farmers = Farmer.query.all()
    return render_template('farmer_dashboard.html', farmers=farmers)


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        user_type = request.form['user_type']
        mobile_number = request.form['mobile_number']

        if user_type == "farmer":
            user = Farmer.query.filter_by(mobile_number=mobile_number).first()
        elif user_type == "buyer":
            user = Buyer.query.filter_by(mobile_number=mobile_number).first()
        else:
            user = None

        if user:
            otp = random.randint(100000, 999999)
            session['otp'] = otp
            session['mobile_number'] = mobile_number
            session['user_type'] = user_type
            print(f"Generated OTP for {mobile_number}: {otp}")  # For testing
            return redirect(url_for('verify_otp'))

        return "User not found!"

    return render_template('login.html')

@app.route('/verify_otp', methods=['GET', 'POST'])
def verify_otp():
    if request.method == 'POST':
        entered_otp = request.form['otp']

        if str(entered_otp) == str(session.get('otp')):
            if session.get('user_type') == "farmer":
                return redirect(url_for('farmer_dashboard'))
            elif session.get('user_type') == "buyer":
                return redirect(url_for('buyer_dashboard'))
        else:
            return "Invalid OTP!"

    return render_template('verify_otp.html')


if __name__ == '__main__':
    with app.app_context():
        db.create_all()  # Creates the database tables
    app.run(debug=True)
