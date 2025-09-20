from db.connection import get_connection
from utils.utils import get_db_url

DB_URL = get_db_url()

def main():
    connection = get_connection(DB_URL)
    print("Database connection established.")
    connection.close()

if __name__ == "__main__":
    main()


