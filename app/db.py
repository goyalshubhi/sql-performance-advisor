import psycopg2

def get_connection():
    try:
        conn = psycopg2.connect(
            dbname="optimizer_demo",
            user="postgres",
            password="Helloworld@27",
            host="localhost",
            port="5432"
        )
        return conn
    except Exception as e:
        print("Connection error:", e)
        return None
