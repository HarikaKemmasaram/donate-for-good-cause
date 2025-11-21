from flask import Blueprint, render_template, request
from db import get_db
from werkzeug.security import generate_password_hash, check_password_hash

auth_bp = Blueprint('auth', __name__, template_folder='../../templates')


# ----------------------------------------
# 1️⃣ CHARITY REGISTRATION (Form-based)
# ----------------------------------------
@auth_bp.route('/register', methods=['GET', 'POST'])
def register_charity():
    if request.method == 'GET':
        return render_template("register_charity.html")

    name = request.form.get("name")
    reg_number = request.form.get("reg_number")
    email = request.form.get("email")
    password = request.form.get("password")
    category = request.form.get("category")
    location = request.form.get("location")
    description = request.form.get("description")

    password_hash = generate_password_hash(password)

    db = get_db()
    cursor = db.cursor()

    cursor.execute("""
        INSERT INTO charities
        (name, registration_number, email, password_hash, category, location, description, status)
        VALUES (%s, %s, %s, %s, %s, %s, %s, 'pending')
    """, (name, reg_number, email, password_hash, category, location, description))

    db.commit()
    cursor.close()
    db.close()

    return "Registration successful! Admin will approve your account."


# ----------------------------------------
# 2️⃣ CHARITY LOGIN (Form-based)
# ----------------------------------------
@auth_bp.route('/login', methods=['GET', 'POST'])
def login_charity():
    if request.method == 'GET':
        return render_template("login_charity.html")

    email = request.form.get("email")
    password = request.form.get("password")

    db = get_db()
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT * FROM charities WHERE email=%s", (email,))
    charity = cursor.fetchone()

    cursor.close()
    db.close()

    if not charity:
        return "Charity not found."

    if not check_password_hash(charity["password_hash"], password):
        return "Incorrect password."

    if charity["status"] != "approved":
        return "Your charity is not approved yet."

    return f"Welcome {charity['name']}!"
