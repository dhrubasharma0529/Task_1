import mysql.connector
from dotenv import load_dotenv
import os
load_dotenv()

def get_mysql_connection():
    """
    Returns a MySQL connection object.
    """
    try:
        conn = mysql.connector.connect(
            host=os.getenv("DB_HOST"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME")
        )

        if conn.is_connected():
            print(f"the connection is established")
            return conn
        else:
            return None

    except mysql.connector.Error as e:
        print("MySQL connection error:", e)
        return None