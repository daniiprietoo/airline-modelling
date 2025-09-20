from sqlalchemy import create_engine

def get_engine(database_url: str):
  return create_engine(database_url)

def get_connection(database_url: str):
  engine = get_engine(database_url)
  connection = engine.connect()
  return connection

