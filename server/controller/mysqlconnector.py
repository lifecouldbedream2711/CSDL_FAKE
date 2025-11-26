# mysqlconnector.py
import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="271125pq",  
        database="job_portal"
    )
