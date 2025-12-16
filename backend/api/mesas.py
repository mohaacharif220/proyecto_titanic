from flask import Blueprint, jsonify
from models.db import get_db_connection

mesas_bp = Blueprint('mesas', __name__)

@mesas_bp.route('/', methods=['GET'])
def get_mesas():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, numero, activa FROM mesas;")
    mesas = [{"id": r[0], "numero": r[1], "activa": r[2]} for r in cur.fetchall()]
    cur.close()
    conn.close()
    return jsonify(mesas)
