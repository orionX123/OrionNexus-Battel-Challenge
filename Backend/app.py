import os
from flask import Flask, request, jsonify, send_from_directory
from flask_jwt_extended import JWTManager
from flask_cors import CORS
from dotenv import load_dotenv
from sqlalchemy import text
from dbConnection.extensions import db, migrate, ma
from config import Config
import psycopg2

load_dotenv()  # Load environment variables


def create_app(config_class=Config):
    app = Flask(__name__, static_folder='static')
    app.config.from_object(config_class)

    # === Initialize Extensions ===
    db.init_app(app)
    migrate.init_app(app, db)
    ma.init_app(app)
    
    CORS(app, origins=os.environ.get("CORS_ORIGINS"))

    return app   

if __name__ == '__main__':
    app = create_app()   
    app.run(host='0.0.0.0', port=5005, debug=True)
