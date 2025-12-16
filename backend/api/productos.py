from flask import Blueprint, jsonify
from models.db import get_db_connection

productos_bp = Blueprint('productos', __name__)

@productos_bp.route('/', methods=['GET'])
def get_productos():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, nombre, precio FROM productos WHERE activo=TRUE;")
    productos = [{"id": r[0], "nombre": r[1], "precio": float(r[2])} for r in cur.fetchall()]
    cur.close()
    conn.close()
    return jsonify(productos)
