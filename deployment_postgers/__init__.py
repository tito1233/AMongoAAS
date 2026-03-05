from sqlalchemy import create_engine
from .db_crator import Base

engine = create_engine('postgresql+psycopg2://{}:{}@{}/{}'.format('MongoPostgres','12345','localhost:5432','AMongoAASPostgres'))
Base.metadata.create_all(engine)
