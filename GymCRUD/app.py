from flask import Flask
from dotenv import load_dotenv
import os

from database import init_db

load_dotenv()

app = Flask(__name__)

DB_HOST = os.getenv('DB_HOST')
DB_PORT = os.getenv('DB_PORT')
DB_NAME = os.getenv('DB_NAME')
DB_USER = os.getenv('DB_USER')
DB_PASSWORD = os.getenv('DB_PASSWORD')

DATABASE_URI = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

app.config['SQLALCHEMY_DATABASE_URI'] = DATABASE_URI
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

init_db(app)

from routes.miembro_routes import miembro_bp
from routes.entrenador_routes import entrenador_bp
from routes.rutina_routes import rutina_bp
from routes.reserva_routes import reserva_bp

app.register_blueprint(miembro_bp)
app.register_blueprint(entrenador_bp)
app.register_blueprint(rutina_bp)
app.register_blueprint(reserva_bp)

if __name__ == '__main__':
    app.run(debug=True)