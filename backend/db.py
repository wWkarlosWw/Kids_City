import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="doremifasollasiDo123.",
        database="kidzone"
    )
