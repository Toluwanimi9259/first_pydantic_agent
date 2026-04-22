import psycopg2

def main():

    try:
        conn = psycopg2.connect(host="localhost",port=8080,database="mydb",user="myuser",password="mypassword")
        cur = conn.cursor()
        cur.execute("SELECT version();")
        print(cur.fetchone())

        cur.close()
        conn.close()
    except Exception as e:
        return f"Failed to reach external service: {e}"
    

    # try:
    #     # Connect to the DB using settings in deps
    #     with psycopg.connect("postgresql://myuser:mypassword@127.0.0.1:5432/mydb") as conn:
    #         with conn.cursor() as cur:
    #             cur.execute("SELECT version();")
    #             version = cur.fetchone()[0]
    #             print(f"Successfully connected to Database. Version: {version}")
    # except Exception as e:
    #     print(f"Database connection failed: {e}. (Ensure a PostgreSQL server is running on localhost:5432)")

if __name__ == "__main__":
    main()


# import psycopg2



