# migrations/run_migrations.py
import os
from flask import current_app
from sqlalchemy import text
from dbConnection.extensions import db

MIGRATIONS_DIR = os.path.join(os.path.dirname(__file__), "sql_migrations")

def run_all_migrations(app):
    with app.app_context():
        engine = db.engine
        with engine.connect() as conn:
            # Step 1: Create migration tracker table if not exists
            conn.execute(text("""
                CREATE TABLE IF NOT EXISTS schema_migrations (
                    version VARCHAR(50) PRIMARY KEY,
                    applied_at TIMESTAMPTZ DEFAULT NOW()
                );
            """))
            conn.commit()

            # Step 2: Get list of already applied migrations
            applied = conn.execute(text(
                "SELECT version FROM schema_migrations ORDER BY version"
            )).fetchall()
            applied_versions = {row[0] for row in applied}

            # Step 3: Get all .sql files in order
            migration_files = sorted([
                f for f in os.listdir(MIGRATIONS_DIR)
                if f.endswith('.sql') and f[0].isdigit()
            ])

            for filename in migration_files:
                version = filename.split('_', 1)[0]  # e.g., "001" from "001_create_businesses.sql"

                if version in applied_versions:
                    print(f"Skipping {filename} (already applied)")
                    continue

                filepath = os.path.join(MIGRATIONS_DIR, filename)
                print(f"Applying {filename}...")

                with open(filepath, 'r', encoding='utf-8') as f:
                    sql = f.read()

                try:
                    conn.execute(text(sql))
                    conn.execute(text(
                        "INSERT INTO schema_migrations (version) VALUES (:v)"
                    ), {"v": version})
                    conn.commit()
                    print(f"Applied {filename}")
                except Exception as e:
                    conn.rollback()
                    print(f"Failed {filename}: {e}")
                    raise