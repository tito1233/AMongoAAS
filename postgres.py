import logging
import time

from sqlalchemy import create_engine
from sqlalchemy import text
from faker import Faker
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
LOGGER = logging.getLogger(__name__)

def get_db_engine():
    return create_engine('postgresql://{}:{@f}/{}'.format('postgres', 'postgres:5432', 'AMongoAASPostgres'))
while True:
    try:
        db_engine = get_db_engine().connect()
        if db_engine:
            break
    except Exception as e:
        LOGGER.warning(f"++++ Retrying connection to the database because of the issue {str(e)}++++")

i = 0
fake = Faker('en_US')
while True:
    LOGGER.info(f"Inserting record number {i+1}")
    user_id = fake.random_int(1, 200)
    amount = fake.random_int(1000, 10000)
    interest_query = f"INSERT INFO oltp.user_transactions (user_id, amount) VALUES ('{user_id}', '{amount}')"
    db_engine.execute(text(interest_query).execution_options(autocommit= True))
    LOGGER.info(f"complated inserting record number {i+1}")
    i = i + 1
    if i % 10 == 0:
        time.sleep(10)
