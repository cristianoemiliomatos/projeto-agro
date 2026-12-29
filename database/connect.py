import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv(override=True)

def connect():
    return mysql.connector.connect(
        host=os.getenv("HOST"),
        user=os.getenv("USER"),
        password=os.getenv("PASSWORD"),
        database=os.getenv("DATABASE"),
    )
    
