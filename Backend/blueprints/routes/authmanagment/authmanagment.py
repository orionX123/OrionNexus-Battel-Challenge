# blueprints/routes/authmanagement.py
from flask import Blueprint, request, jsonify
from dbConnection.connection import get_db_connection
from blueprints.models.authmanagment.authmanagment import insert_user_into_db
import requests
from datetime import datetime, timedelta
from jose import jwt
import os
import uuid

auth_bp = Blueprint('auth', __name__, url_prefix='/auth')

SECRET_KEY = os.getenv("SECRET_KEY", "your-very-strong-secret-key-change-in-production-2025")

@auth_bp.route('/google/validate', methods=['POST'])  
def validate_google_token():
    data = request.get_json()
    id_token = data.get("id_token") if data else None

    if not id_token:
        return jsonify({"error": "No ID token provided"}), 400

    # Verify token with Google
    response = requests.get(f"https://oauth2.googleapis.com/tokeninfo?id_token={id_token}")
    if response.status_code != 200:
        return jsonify({"error": "Invalid or expired Google token"}), 401

    info = response.json()
    data["email"] = info.get("email")
    data["google_id"] = info.get("sub")
    data["name"] = info.get("name", "")
    data["picture"] = info.get("picture", "")
    data["given_name"] = info.get("given_name", "")
    data["family_name"] = info.get("family_name", "")
    data["id"] = str(uuid.uuid4())

    if not data["email"]:
        return jsonify({"error": "Email not received from Google"}), 400
    
    

    result = insert_user_into_db(data)
    if not result["success"]:
        return jsonify({"error": result["error"]}), 500

    return jsonify(result), 200