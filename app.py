from flask import Flask, render_template, request, redirect, session
from models.models import db, User, Bus, Train, Booking
from config import Config

app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)

# --------------------------------------------------
# DATABASE INITIALIZATION
# --------------------------------------------------
def create_tables():
    db.create_all()

    # Insert sample buses (only once)
    if not Bus.query.first():
        b1 = Bus(name="Express Bus", source="Pune", destination="Mumbai", seats=40, price=300)
        b2 = Bus(name="Sleeper Bus", source="Nagpur", destination="Pune", seats=30, price=700)
        db.session.add_all([b1, b2])
        db.session.commit()

    # Insert sample trains (only once)
    if not Train.query.first():
        t1 = Train(name="Intercity Express", source="Pune", destination="Mumbai", seats=200, price=150)
        t2 = Train(name="Rajdhani", source="Delhi", destination="Mumbai", seats=300, price=900)
        t3 = Train(name="Manjari Daund Demu", source="Manjari BK", destination="Daund", seat=100, price=20)
        db.session.add_all([t1, t2, t3])
        db.session.commit()

    


# Run DB setup when app starts
with app.app_context():
    create_tables()

# --------------------------------------------------
# ROUTES
# --------------------------------------------------

# HOME
@app.route('/')
def home():
    if "user" not in session:
        return redirect('/login')
    return render_template("index.html", username=session['user'])


# LOGIN
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == "POST":
        username = request.form['username']
        password = request.form['password']

        user = User.query.filter_by(username=username).first()

        if user and user.check_password(password):
            session['user'] = username
            return redirect('/')
        return "Invalid Credentials!"

    return render_template("login.html")


# REGISTER
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == "POST":
        username = request.form['username']
        password = request.form['password']

        if User.query.filter_by(username=username).first():
            return "User already exists!"

        user = User(username=username)
        user.set_password(password)

        db.session.add(user)
        db.session.commit()

        return redirect('/login')

    return render_template("register.html")


# LOGOUT
@app.route('/logout')
def logout():
    session.pop("user", None)
    return redirect('/login')


# BUS LIST
@app.route('/buses')
def buses():
    if "user" not in session:
        return redirect('/login')

    data = Bus.query.all()
    return render_template("buses.html", buses=data)


# BOOK BUS
@app.route('/book_bus/<int:id>', methods=['GET', 'POST'])
def book_bus(id):
    if "user" not in session:
        return redirect('/login')

    bus = Bus.query.get_or_404(id)

    if request.method == "POST":
        seats = int(request.form['seats'])
        total = seats * bus.price

        booking = Booking(
            user=session['user'],
            transport_type="Bus",
            transport_name=bus.name,
            source=bus.source,
            destination=bus.destination,
            seats=seats,
            total_price=total
        )

        db.session.add(booking)
        db.session.commit()
        return redirect('/bookings')

    return render_template("book_bus.html", bus=bus)


# TRAIN LIST
@app.route('/trains')
def trains():
    if "user" not in session:
        return redirect('/login')

    data = Train.query.all()
    return render_template("trains.html", trains=data)


# BOOK TRAIN
@app.route('/book_train/<int:id>', methods=['GET', 'POST'])
def book_train(id):
    if "user" not in session:
        return redirect('/login')

    train = Train.query.get_or_404(id)

    if request.method == "POST":
        seats = int(request.form['seats'])
        total = seats * train.price

        booking = Booking(
            user=session['user'],
            transport_type="Train",
            transport_name=train.name,
            source=train.source,
            destination=train.destination,
            seats=seats,
            total_price=total
        )

        db.session.add(booking)
        db.session.commit()
        return redirect('/bookings')

    return render_template("book_train.html", train=train)


# BOOKINGS
# @app.route('/bookings')
# def get_bookings():
#     if "user" not in session:
#         return redirect('/login')

#     data = Booking.query.filter_by(user=session['user']).all()
#     return render_template("bookings.html", bookings=data)

@app.route('/bookings')
def get_bookings():
    if "user" not in session:
        return redirect('/login')

    bookings = Booking.query.filter_by(
        user=session['user'],
        status="Confirmed"
    ).all()

    return render_template("bookings.html", bookings=bookings)


# CANCEL BOOKING
@app.route('/cancel/<int:id>')
def cancel_ticket(id):
    if "user" not in session:
        return redirect('/login')

    booking = Booking.query.get_or_404(id)

    if booking.user != session['user']:
        return "Unauthorized!"

    booking.status = "Cancelled"
    db.session.commit()

    return redirect('/bookings')


# TICKET VIEW
@app.route('/ticket/<int:id>')
def ticket(id):
    if "user" not in session:
        return redirect('/login')

    booking = Booking.query.get_or_404(id)

    if booking.user != session['user']:
        return "Unauthorized!"

    return render_template("ticket.html", booking=booking)


# --------------------------------------------------
# RUN APP
# --------------------------------------------------
if __name__ == "__main__":
    app.run(debug=True)
