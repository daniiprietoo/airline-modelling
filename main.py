import os 
from db.connection import get_connection
from dotenv import load_dotenv

load_dotenv()

DB_URL = f"mysql+mysqlconnector://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}@{os.getenv('DB_HOST')}/{os.getenv('DB_NAME')}"

def main():
    connection = get_connection(DB_URL)
    print("Database connection established.")
    connection.close()

if __name__ == "__main__":
    main()
