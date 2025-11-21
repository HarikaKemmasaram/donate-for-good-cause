from flask import Blueprint, jsonify
from db import get_db

feed_bp = Blueprint('feed', __name__, url_prefix='/feed')


# -----------------------------------
# Fetch donation feed (latest first)
# -----------------------------------
@feed_bp.route('/', methods=['GET'])
def get_feed():
    conn = get_db()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT donations.*, charities.name AS charity_name
        FROM donations
        JOIN charities ON donations.charity_id = charities.id
        ORDER BY donations.created_at DESC
    """)

    feed = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify(feed), 200
