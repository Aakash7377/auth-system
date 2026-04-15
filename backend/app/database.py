import mysql.connector
from mysql.connector import pooling
from contextlib import contextmanager
from app.config import config

class Database:
    def __init__(self):
        self.connection_pool = pooling.MySQLConnectionPool(
            pool_name="mypool",
            pool_size=10,
            host=config.MYSQL_HOST,
            user=config.MYSQL_USER,
            password=config.MYSQL_PASSWORD,
            database=config.MYSQL_DATABASE
        )
    
    @contextmanager
    def get_connection(self):
        connection = self.connection_pool.get_connection()
        try:
            yield connection
            connection.commit()
        except Exception:
            connection.rollback()
            raise
        finally:
            connection.close()

db = Database()