from flask import Blueprint, jsonify
from models.db import get_db_connection

stock_bp = Blueprint('stock', __name__)

@stock_bp.route('/', methods=['GET'])
def get_stock():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT p.id, p.nombre, s.cantidad
        FROM productos p
        JOIN stock s ON p.id = s.producto_id
        WHERE p.activo=TRUE;
    """)
    stock = [{"id": r[0], "nombre": r[1], "cantidad": r[2]} for r in cur.fetchall()]
    cur.close()
    conn.close()
    return jsonify(stock)
