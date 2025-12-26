import pandas as pd
import pyodbc
import os
from datetime import datetime

# --- CONFIGURATION ---

# 1. SERVER CONNECTION
# OPTION A: For Local Testing (Use this right now)
#SERVER = r'ROYSHP\FYT' 

# OPTION B: For Docker (Uncomment this line later when building the container)
SERVER = 'host.docker.internal'

DATABASE = 'BankWarehouseDB'

# 2. AUTHENTICATION
# We use the specific SQL Login we just created, not Windows Auth.
USERNAME = 'etl_user'
PASSWORD = 'StrongPassword123!'

def get_db_connection():
    try:
        # Connect using the SQL Login (UID/PWD)
        conn = pyodbc.connect(
            f'DRIVER={{ODBC Driver 17 for SQL Server}};'
            f'SERVER={SERVER};'
            f'DATABASE={DATABASE};'
            f'UID={USERNAME};'
            f'PWD={PASSWORD};'
        )
        return conn
    except Exception as e:
        print(f"❌ DB Error: {e}")
        return None

def extract_and_load():
    print(f"⏳ Attempting to connect to {SERVER} as {USERNAME}...")
    
    conn = get_db_connection()
    if not conn:
        print("❌ Connection Failed. Check your SQL User permissions.")
        return

    print("🔌 Connected to SQL Server successfully!")

    # 1. EXTRACT (Pull data from the Silver Layer)
    try:
        query = "SELECT * FROM stg_customers"
        # Using pure SQL execution first to avoid Pandas driver warnings
        df = pd.read_sql(query, conn)
        print(f"📥 Extracted {len(df)} rows.")
    except Exception as e:
        print(f"❌ Query Error: {e}")
        conn.close()
        return
    
    conn.close()

    # 2. TRANSFORM (Add metadata)
    df['archived_at'] = datetime.now()

    # 3. LOAD (Save to Data Lake structure)
    today_str = datetime.now().strftime('%Y-%m-%d')
    output_dir = f"data_lake/ingested_date={today_str}"
    
    # Create the folder if it doesn't exist
    os.makedirs(output_dir, exist_ok=True)
    
    output_file = f"{output_dir}/customers.parquet"
    
    # Save as Parquet
    df.to_parquet(output_file, engine='pyarrow', index=False)
    
    print(f"💾 Data saved to Lake: {output_file}")
    print("✅ Job Complete.")

if __name__ == "__main__":
    extract_and_load()