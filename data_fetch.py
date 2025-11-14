# data_fetch.py

import pandas as pd

def fetch_churn_data(conn):
    query = """
    SELECT 
        c.customer_id,
        c.status,
        DATEDIFF(CURDATE(), c.signup_date) AS days_since_signup,
        COALESCE(SUM(t.amount), 0) AS total_spent
    FROM customers c
    LEFT JOIN transactions t ON c.customer_id = t.customer_id
    GROUP BY c.customer_id
    """
    
    df = pd.read_sql(query, conn)
    return df
