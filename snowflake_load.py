import snowflake.connector
from snowflake.connector.pandas_tools import write_pandas

def load_to_snowflake(df):
    conn = snowflake.connector.connect(
        user="YOUR_USER",
        password="YOUR_PASSWORD",
        account="YOUR_ACCOUNT",
        warehouse="COMPUTE_WH",
        database="FINANCE_DB",
        schema="MARKET_DATA"
    )

    write_pandas(conn, df, table_name="STOCK_PRICES")
    conn.close()
