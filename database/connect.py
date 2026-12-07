import mysql.connector
from dotenv import load_dotenv
import os

load_dotenv(override=True)

def connect():
    connect = mysql.connector.connect(
        host=os.getenv("HOST"),
        user=os.getenv("USER"),
        password=os.getenv("PASSWORD"),
        database=os.getenv("DATABASE")

    )
    return connect
    