


import mysql.connector


def get_connection():
    print("🧪 Trying to connect...")
    try:
        
        conn = mysql.connector.connect(
            host='localhost',
            user='root',
            password='ash@2004',
            database='churn_db',
            use_pure=True
            
        )
        print(f"✅ Connected to MySQL ")
        return conn
    except mysql.connector.Error as err:
        print(f"❌ Connection failed: {err}")
        return None








