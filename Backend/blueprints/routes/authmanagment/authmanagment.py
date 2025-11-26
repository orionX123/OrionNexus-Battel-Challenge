# blueprints/routes/authmanagement.py
from flask import Blueprint, request, jsonify
from dbConnection.connection import get_db_connection
from models.authmanagment.authmanagment import User
import requests
from datetime import datetime, timedelta
from jose import jwt
import os

auth_bp = Blueprint('auth', __name__, url_prefix='/auth')

# Your JWT secret — put this in .env later
SECRET_KEY = os.getenv("SECRET_KEY", "your-very-strong-secret-key-change-in-production-2025")

@auth_bp.route('auth/google/validate', methods=['POST'])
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
    email = info.get("email")
    google_id = info.get("sub")          
    name = info.get("name", "")
    picture = info.get("picture", "")
    given_name = info.get("given_name", "")
    family_name = info.get("family_name", "")

    if not email:
        return jsonify({"error": "Email not received from Google"}), 400

    # Connect to DB
    conn = get_db_connection()
    if not conn:
        return jsonify({"error": "Database connection failed"}), 500

    try:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT id, google_id, username, full_name, avatar 
                FROM users 
                WHERE email = %s
            """, (email,))
            row = cur.fetchone()

            if not row:
                # First time user → create new account
                username = given_name or name or email.split("@")[0]
                cur.execute("""
                    INSERT INTO users 
                    (email, google_id, username, full_name, avatar, is_google_user)
                    VALUES (%s, %s, %s, %s, %s, %s)
                    RETURNING id
                """, (email, google_id, username, name or f"{given_name} {family_name}".strip(), picture, True))
                user_id = cur.fetchone()[0]
                conn.commit()

            else:
                user_id = row[0]
                current_google_id = row[1]

                # If google_id was missing before, update it now
                if not current_google_id:
                    cur.execute("""
                        UPDATE users 
                        SET google_id = %s, avatar = %s, full_name = %s 
                        WHERE id = %s
                    """, (google_id, picture, name or f"{given_name} {family_name}".strip(), user_id))
                    conn.commit()

            # Create Python User object
            user = User(
                id=user_id,
                email=email,
                google_id=google_id,
                username=given_name or name or email.split("@")[0],
                full_name=name or f"{given_name} {family_name}".strip(),
                avatar=picture
            )

            # Generate secure JWT token (valid for 7 days)
            token = jwt.encode({
                "user_id": user.id,
                "email": user.email,
                "exp": datetime.utcnow() + timedelta(days=7)
            }, SECRET_KEY, algorithm="HS256")

            return jsonify({
                "message": "Login successful",
                "token": token,
                "user": user.to_dict()
            }), 200

    except Exception as e:
        conn.rollback()
        print(f"DB Error: {e}")
        return jsonify({"error": "Internal server error"}), 500

    finally:
        conn.close()