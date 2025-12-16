from flask import Flask
from flask_cors import CORS
import logging

# Importar Blueprints
from api.productos import productos_bp
from api.mesas import mesas_bp
from api.pedidos import pedidos_bp
from api.stock import stock_bp
from api.reservas import reservas_bp

# Configuración logging
logging.basicConfig(
    filename='app.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

app = Flask(__name__)
CORS(app)  # Permitir acceso desde React

# Registrar endpoints
app.register_blueprint(productos_bp, url_prefix='/api/productos')
app.register_blueprint(mesas_bp, url_prefix='/api/mesas')
app.register_blueprint(pedidos_bp, url_prefix='/api/pedidos')
app.register_blueprint(stock_bp, url_prefix='/api/stock')
app.register_blueprint(reservas_bp, url_prefix='/api/reservas')

if __name__ == "__main__":
    app.run(debug=True)
