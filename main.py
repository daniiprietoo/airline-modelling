from db.connection import get_engine
from db.load_data import load_data
from db.model import create_tables
from utils.utils import get_db_url

DB_URL = get_db_url()

def main():
    engine = get_engine(DB_URL)

    create_tables(engine) #if you want to reset the tables or create them for the first time

    load_data(engine)

if __name__ == "__main__":
    main()


