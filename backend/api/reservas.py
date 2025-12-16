from flask import Blueprint, request, jsonify
from models.db import get_db_connection
import logging

reservas_bp = Blueprint('reservas', __name__)

@reservas_bp.route('/', methods=['POST'])
def crear_reserva():
    data = request.json
    nombre = data.get("nombre")
    email = data.get("email")
    fecha_reserva = data.get("fecha_reserva")
    consentimiento = data.get("consentimiento", False)

    conn = get_db_connection()
    cur = conn.cursor()
    try:
        cur.execute("""
            INSERT INTO reservas (nombre, email, fecha_reserva, consentimiento)
            VALUES (%s, %s, %s, %s) RETURNING id;
        """, (nombre, email, fecha_reserva, consentimiento))
        reserva_id = cur.fetchone()[0]
        conn.commit()
        logging.info(f"Reserva creada: {nombre}, id {reserva_id}, fecha {fecha_reserva}, consentimiento {consentimiento}")
        return jsonify({"reserva_id": reserva_id})
    except Exception as e:
        conn.rollback()
        logging.error(f"Error al crear reserva: {str(e)}")
        return jsonify({"error": str(e)}), 500
    finally:
        cur.close()
        conn.close()
