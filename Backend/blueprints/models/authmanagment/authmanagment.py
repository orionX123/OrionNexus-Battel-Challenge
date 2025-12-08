from flask import request
from dbConnection.connection import get_db_connection
from psycopg2.extras import RealDictCursor


def insert_user_into_db(data):
    conn = get_db_connection()
    if not conn:
        return {'success': False, 'error': 'Database connection failed'}

    try:
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        
        query = """
            Insert into users (id,email, google_id, name, picture, given_name, family_name)
            VALUES (%(id)s, %(email)s, %(google_id)s, %(name)s, %(picture)s, %(given_name)s, %(family_name)s)
            RETURNING *;
            """
        cursor.execute(query, data)
        user = cursor.fetchone()
        if not user:
            return {'success': False, 'error': 'User insertion failed'}
        
        conn.commit()
        
        return {'success': True, 'user': user, 'message': 'User inserted successfully'}
    except Exception as e:
        return {'success': False, 'error': str(e)}
    finally:
        conn.close()