from flask import Blueprint, request, jsonify
from db import get_db


charities_bp = Blueprint('charities', __name__, url_prefix='/charities')


# ----------------------------
# 1. Register a new charity
# ----------------------------
@charities_bp.route('/register', methods=['POST'])
def register_charity():
    data = request.json

    name = data.get("name")
    email = data.get("email")
    phone = data.get("phone")
    address = data.get("address")
    description = data.get("description")

    conn = get_db()
    cursor = conn.cursor()

    sql = """
        INSERT INTO charities (name, email, phone, address, description)
        VALUES (%s, %s, %s, %s, %s)
    """
    cursor.execute(sql, (name, email, phone, address, description))
    conn.commit()

    cursor.close()
    conn.close()

    return jsonify({"message": "Charity registered successfully!"}), 201


# ----------------------------
# 2. Get all charities
# ----------------------------
@charities_bp.route('/', methods=['GET'])
def get_charities():
    conn = get_db()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM charities ORDER BY created_at DESC")
    result = cursor.fetchall()

    cursor.close()
    conn.close()
    return jsonify(result), 200


# ----------------------------
# 3. Get single charity details
# ----------------------------
@charities_bp.route('/<int:charity_id>', methods=['GET'])
def get_charity(charity_id):
    conn = get_db()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM charities WHERE id = %s", (charity_id,))
    result = cursor.fetchone()

    cursor.close()
    conn.close()

    if result:
        return jsonify(result), 200
    return jsonify({"error": "Charity not found"}), 404
