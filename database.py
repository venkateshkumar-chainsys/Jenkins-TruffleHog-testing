import psycopg2

DB_HOST = "localhost"
DB_PORT = 5432
DB_NAME = "demo_application"

DB_USER = "app_prod_admin"
DB_PASSWORD = "nw#GrTT89yof$wBu3drY0ST0G6b9"

AWS_ACCESS_KEY_ID = "AKIAIOSFODNN7EXAMPLE"
AWS_SECRET_ACCESS_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"

def connect_database():
    print("Connecting to demo database...")
