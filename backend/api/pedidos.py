from flask import Blueprint, request, jsonify
from models.db import get_db_connection
import logging

pedidos_bp = Blueprint('pedidos', __name__)

@pedidos_bp.route('/', methods=['POST'])
def crear_pedido():
    data = request.json
    mesa_id = data.get('mesa_id')
    caja_id = data.get('caja_id')
    productos = data.get('productos')  # lista de {producto_id, cantidad}

    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            "INSERT INTO pedidos (mesa_id, caja_id, total) VALUES (%s, %s, %s) RETURNING id;",
            (mesa_id, caja_id, 0)
        )
        pedido_id = cur.fetchone()[0]
        total = 0

        for p in productos:
            cur.execute("SELECT precio FROM productos WHERE id=%s;", (p['producto_id'],))
            precio = float(cur.fetchone()[0])
            cur.execute(
                "INSERT INTO pedido_detalle (pedido_id, producto_id, cantidad, precio_unitario) VALUES (%s, %s, %s, %s);",
                (pedido_id, p['producto_id'], p['cantidad'], precio)
            )
            total += precio * p['cantidad']

            # Reducir stock
            cur.execute("UPDATE stock SET cantidad = cantidad - %s WHERE producto_id=%s;", (p['cantidad'], p['producto_id']))

        cur.execute("UPDATE pedidos SET total=%s WHERE id=%s;", (total, pedido_id))
        conn.commit()

        logging.info(f"Pedido creado: mesa {mesa_id}, pedido {pedido_id}, total {total}€")
        return jsonify({"pedido_id": pedido_id, "total": total})

    except Exception as e:
        conn.rollback()
        logging.error(f"Error al crear pedido: {str(e)}")
        return jsonify({"error": str(e)}), 500
    finally:
        cur.close()
        conn.close()
