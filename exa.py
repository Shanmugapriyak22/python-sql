import uuid
import random
from datetime import datetime, timedelta

start_date = datetime(2020, 1, 1)
end_date = datetime(2025, 8, 5)

for i in range(200):
    
    txn_id = str(uuid.uuid4()).replace('-', '')  # 32 characters
    desired_length = 5
    short_id = unique_id[:desired_length]  # Take first 20 characters


    customer_id = i  # Assumes customers 1-100 exist
    date = start_date + timedelta(days=random.randint(0, (end_date - start_date).days))
    amount = round(random.uniform(10.00, 1000.00), 2)  # Valid DECIMAL(10,2)
    print(f"({short_id}, {customer_id}, '{date.strftime('%Y-%m-%d')}', {amount}),")
  
