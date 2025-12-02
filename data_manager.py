import random
import os
import psycopg
from typing import Optional

class DataManager:
    def __init__(self):
        self.db_url = os.getenv("DATABASE_URL")
        self.affirmations = [
            "You are capable of amazing things.",
            "Today is a fresh start.",
            "You are stronger than you think.",
            "Believe in yourself and all that you are.",
            "Your potential is limitless.",
            "You are worthy of love and respect.",
            "Every day is a new opportunity.",
            "You have the power to create change.",
            "Trust the process.",
            "You are enough just as you are."
        ]

    def get_connection(self):
        return psycopg.connect(self.db_url)

    def seed_data(self):
        """Seeds the database with initial affirmations if empty."""
        try:
            with self.get_connection() as conn:
                with conn.cursor() as cur:
                    # Check if table is empty
                    cur.execute("SELECT COUNT(*) FROM affirmation")
                    count = cur.fetchone()[0]
                    
                    if count == 0:
                        print("Seeding database with initial affirmations...")
                        for affirmation in self.affirmations:
                            cur.execute(
                                "INSERT INTO affirmation (content, tags) VALUES (%s, %s)",
                                (affirmation, [])
                            )
                        conn.commit()
                        print("Seeding complete.")
                    else:
                        print("Database already contains data. Skipping seed.")
        except Exception as e:
            print(f"Error seeding data: {e}")

    def get_random_affirmation(self) -> str:
        """Returns a random affirmation from the database."""
        try:
            with self.get_connection() as conn:
                with conn.cursor() as cur:
                    cur.execute("SELECT content FROM affirmation ORDER BY RANDOM() LIMIT 1")
                    result = cur.fetchone()
                    if result:
                        return result[0]
                    return "No affirmations found."
        except Exception as e:
            print(f"Error fetching affirmation: {e}")
            return "Error connecting to database."
