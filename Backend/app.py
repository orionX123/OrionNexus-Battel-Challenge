import os
from flask import Flask, request, jsonify, send_from_directory
from flask_jwt_extended import JWTManager
from flask_cors import CORS
from dotenv import load_dotenv
from sqlalchemy import text
from dbConnection.extensions import db, migrate, ma
from config import Config
from blueprints.routes.authmanagment.authmanagment import auth_bp
from migrations.run_migrations import run_all_migrations

load_dotenv()  # Load environment variables


def create_app(config_class=Config):
    app = Flask(__name__, static_folder='static')
    app.config.from_object(config_class)

    # === Initialize Extensions ===
    db.init_app(app)
    migrate.init_app(app, db)
    ma.init_app(app)
    app.register_blueprint(auth_bp)
    
    run_all_migrations(app)
    
    # CORS(app, origins=os.environ.get("CORS_ORIGINS"))

    return app   

if __name__ == '__main__':
    app = create_app()   
    app.run(host='0.0.0.0', port=5005, debug=True)
