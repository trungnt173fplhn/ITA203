# Kết nối csld
import os
import psycopg2
import psycopg2.extras
from dotenv import load_dotenv
load_dotenv()
def get_connection():
    try:
        connection = psycopg2.connect(
            host=os.getenv("DB_HOST"),
            port=int(os.getenv("DB_PORT")),
            database=os.getenv("DB_NAME"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            cursor_factory=psycopg2.extras.RealDictCursor 
            
        )
        return connection
    except Exception as e:
        print(f"Error connecting to the database: {e}")
        return None