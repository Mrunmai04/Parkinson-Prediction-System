import mysql.connector
from mysql.connector import Error

try:
    db = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",  
        database="parkinson_db"
    )
    if db.is_connected():
        print("Successfully connected to the database: parkinson_db")
except Error as e:
    print(f"Error while connecting to MySQL: {e}")