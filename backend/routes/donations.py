from flask import Blueprint, request, jsonify
from db import get_db


donations_bp = Blueprint('donations', __name__, url_prefix='/donations')


# ---------------------------------
# 1. Donate money
# ---------------------------------
@donations_bp.route('/money', methods=['POST'])
def donate_money():
    data = request.json

    donor_name = data.get("donor_name")
    charity_id = data.get("charity_id")
    amount = data.get("amount")
    message = data.get("message")

    conn = get_db()
    cursor = conn.cursor()

    sql = """
        INSERT INTO donations (donor_name, charity_id, amount, message, type)
        VALUES (%s, %s, %s, %s, 'money')
    """
    cursor.execute(sql, (donor_name, charity_id, amount, message))
    conn.commit()

    cursor.close()
    conn.close()

    return jsonify({"message": "Money donation recorded!"}), 201


# ---------------------------------
# 2. Donate goods
# ---------------------------------
@donations_bp.route('/goods', methods=['POST'])
def donate_goods():
    data = request.json

    donor_name = data.get("donor_name")
    charity_id = data.get("charity_id")
    item_name = data.get("item_name")
    quantity = data.get("quantity")
    message = data.get("message")

    conn = get_db()
    cursor = conn.cursor()

    sql = """
        INSERT INTO donations (donor_name, charity_id, item_name, quantity, message, type)
        VALUES (%s, %s, %s, %s, %s, 'goods')
    """
    cursor.execute(sql, (donor_name, charity_id, item_name, quantity, message))
    conn.commit()

    cursor.close()
    conn.close()

    return jsonify({"message": "Goods donation recorded!"}), 201
