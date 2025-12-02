import psycopg
from psycopg import sql

def setup_database():
    # Connect to default 'postgres' database to create user and db
    try:
        print("Connecting to 'postgres' database...")
        # Try connecting without user/password (local trust) or use env vars if needed
        # We assume the current system user has access to 'postgres' db
        conn = psycopg.connect("dbname=postgres")
        conn.autocommit = True
        cur = conn.cursor()
        
        # 1. Create User
        print("Checking/Creating user 'da_user'...")
        cur.execute("SELECT 1 FROM pg_roles WHERE rolname='da_user'")
        if not cur.fetchone():
            cur.execute("CREATE USER da_user WITH PASSWORD 'change_me_please'")
            print("User 'da_user' created.")
        else:
            print("User 'da_user' already exists.")

        # 2. Create Database
        print("Checking/Creating database 'daily_affirmation_db'...")
        cur.execute("SELECT 1 FROM pg_database WHERE datname='daily_affirmation_db'")
        if not cur.fetchone():
            cur.execute("CREATE DATABASE daily_affirmation_db OWNER da_user")
            print("Database 'daily_affirmation_db' created.")
        else:
            print("Database 'daily_affirmation_db' already exists.")
            
        cur.close()
        conn.close()
        
        # 3. Create Schema in the new database
        print("Connecting to 'daily_affirmation_db' to create schema...")
        conn = psycopg.connect("dbname=daily_affirmation_db user=da_user password=change_me_please host=localhost")
        conn.autocommit = True
        cur = conn.cursor()
        
        # Enable UUID extension
        cur.execute('CREATE EXTENSION IF NOT EXISTS "uuid-ossp"')
        
        # Create Table
        print("Creating table 'affirmation'...")
        cur.execute("""
            CREATE TABLE IF NOT EXISTS affirmation (
                id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
                content TEXT NOT NULL,
                tags TEXT[],
                last_updated TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Create Index
        cur.execute("CREATE INDEX IF NOT EXISTS idx_affirmation_tags ON affirmation USING GIN (tags)")
        
        print("Schema setup complete.")
        cur.close()
        conn.close()
        
    except Exception as e:
        print(f"Setup failed: {e}")

if __name__ == "__main__":
    setup_database()
