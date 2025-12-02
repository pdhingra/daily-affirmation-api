import psycopg
import os
from dotenv import load_dotenv

load_dotenv()

db_url = os.getenv("DATABASE_URL")
print(f"Connecting to: {db_url}")

try:
    conn = psycopg.connect(db_url)
    print("Connection successful!")
    with conn.cursor() as cur:
        cur.execute("SELECT 1")
        print("Query successful!")
        
        # Check if table exists
        cur.execute("SELECT to_regclass('public.affirmation')")
        result = cur.fetchone()[0]
        if result:
            print("Table 'affirmation' exists.")
        else:
            print("Table 'affirmation' DOES NOT exist.")
            
    conn.close()
except Exception as e:
    print(f"Connection failed: {e}")
