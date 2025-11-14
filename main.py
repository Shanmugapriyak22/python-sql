# main.py

from db_config import get_connection
from data_fetch import fetch_churn_data
from visualize import create_charts
from export import export_to_csv

def main():
    print("🔌 Connecting to database...")
    conn = get_connection()

    if conn is None:
        print("❌ Exiting: Could not connect to database.")
        return

    print("📥 Fetching churn data...")
    df = fetch_churn_data(conn)

    print("📊 Creating visualizations...")
    create_charts(df)

    print("💾 Exporting to CSV...")
    export_to_csv(df, "churn_summary.csv")

    print("✅ Done! Churn report generated.")

if __name__ == "__main__":
    main()
