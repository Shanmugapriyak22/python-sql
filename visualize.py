# visualize.py

import matplotlib.pyplot as plt
import seaborn as sns

def create_charts(df):
    # 1. Pie Chart - Churn vs Active
    churn_counts = df['status'].value_counts()
    churn_counts.plot.pie(autopct='%1.1f%%', startangle=90)
    plt.title('Customer Status: Churned vs Active')
    plt.ylabel('')
    plt.tight_layout()
    plt.show()

    # 2. Bar Chart - Total Spend by Status
    sns.barplot(data=df, x='status', y='total_spent')
    plt.title('Total Spend: Churned vs Active Customers')
    plt.tight_layout()
    plt.show()

    # 3. Histogram - Days Since Signup by Status
    sns.histplot(data=df, x='days_since_signup', hue='status', kde=True)
    plt.title('Days Since Signup Distribution')
    plt.tight_layout()
    plt.show()

