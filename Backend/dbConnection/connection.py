import psycopg2
from psycopg2.extras import RealDictCursor
from flask import current_app
from urllib.parse import urlparse
import bcrypt

def get_db_connection():
    try:
        db_uri = current_app.config['SQLALCHEMY_DATABASE_URI']
        result = urlparse(db_uri)

        connection = psycopg2.connect(
            database=result.path[1:],  # remove leading slash
            user=result.username,
            password=result.password,
            host=result.hostname,
            port=result.port
        )
        print("Database connection established.")
        return connection
    except Exception as e:
        print(f"Error connecting to DB: {e}")
        return None

def hash_password(password):
    salt = bcrypt.gensalt()
    hashed_password = bcrypt.hashpw(password.encode('utf-8'), salt)
    return hashed_password.decode('utf-8')

def verify_password(stored_hash, password):
    if isinstance(stored_hash, str):
        stored_hash = stored_hash.encode('utf-8')
    return bcrypt.checkpw(password.encode('utf-8'), stored_hash)
