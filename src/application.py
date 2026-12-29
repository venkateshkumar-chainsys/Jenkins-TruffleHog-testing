
import os
import psycopg2
import requests
import boto3

# ==========================================
# DATABASE CONFIGURATION
# ==========================================

DB_HOST = "192.168.51.95"
DB_PORT = 5432
DB_NAME = "employee_db"
DB_USER = "postgres"

# DEMO: Intentionally hardcoded credential
DB_PASSWORD = "ProductionDB@2026!Secure"

DATABASE_URL = (
    f"postgresql://{DB_USER}:{DB_PASSWORD}"
    f"@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

# ==========================================
# AWS CONFIGURATION
# ==========================================

# DEMO: Fake AWS credentials
AWS_ACCESS_KEY_ID = "AKIA47CR2W8N9M5Q3X2P"
AWS_SECRET_ACCESS_KEY = (
    "9kL2mP8vR4xW7qN1zB6cT0jF5hG3dS8yV2nM4pQ1"
)

AWS_REGION = "ap-south-1"

# ==========================================
# API CONFIGURATION
# ==========================================

API_BASE_URL = "https://api.example.com"

# DEMO: Fake API credential
API_KEY = "sk_test_51AbCdEfGhIjKlMnOpQrStUvWxYz0123456789"

# ==========================================
# APPLICATION
# ==========================================

def connect_database():
    print("Connecting to database...")
    print(f"Database host: {DB_HOST}")

def call_external_api():
    headers = {
        "Authorization": f"Bearer {API_KEY}"
    }

    print("Calling external API...")

def main():
    print("Application started")
    connect_database()
    call_external_api()

if __name__ == "__main__":
    main()

