import mysql.connector

def get_db_connection():
    conn = mysql.connector.connect(
        host="tramway.proxy.rlwy.net",
        user="root",
        password="CkjQqbvmmpblZmyrmLnlSEVAAURNRlRt",
        database="railway",
        port=25079
    )
    return conn
