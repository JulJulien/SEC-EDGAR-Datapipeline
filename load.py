import duckdb

con = duckdb.connect("data/finance.duckdb")

con.execute("""
    CREATE OR REPLACE TABLE assets AS
    SELECT * FROM 'data/clean/assets.csv'
""")

print(con.sql("""
    SELECT company, COUNT(*) AS num_rows, MAX("end") AS latest_date
    FROM assets
    GROUP BY company
"""))

con.close()