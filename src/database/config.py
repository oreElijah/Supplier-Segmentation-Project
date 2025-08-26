import os
import databases

from dotenv import load_dotenv
import sqlalchemy

load_dotenv()

metadata = sqlalchemy.MetaData()

user_table = sqlalchemy.Table(
    "user",
    metadata,
    sqlalchemy.Column("id", sqlalchemy.Integer, primary_key=True),
    sqlalchemy.Column("first_name", sqlalchemy.String),
    sqlalchemy.Column("middle_name", sqlalchemy.String),
    sqlalchemy.Column("last_name", sqlalchemy.String),
    sqlalchemy.Column("email", sqlalchemy.String, unique=True),
    sqlalchemy.Column("password", sqlalchemy.String),
    sqlalchemy.Column("confirmed", sqlalchemy.Boolean, default=False)
)

supplier_info_table = sqlalchemy.Table("supplierinfo", metadata,
sqlalchemy.Column("id", sqlalchemy.Integer,primary_key=True, autoincrement=True),
sqlalchemy.Column("retail_sales", sqlalchemy.Float),
sqlalchemy.Column("retail_transfers", sqlalchemy.Float),
sqlalchemy.Column("warehouse_sales", sqlalchemy.Float),
sqlalchemy.Column("recency", sqlalchemy.Integer),
sqlalchemy.Column("cluster", sqlalchemy.Integer)
                                       )

DATABASE_URL = os.environ.get("DATABASE_URL")

if DATABASE_URL is None:
    raise ValueError("Database URL has not been set or is in accessible")

database = databases.Database(DATABASE_URL)
engine = sqlalchemy.create_engine(DATABASE_URL)

async def connect_db():
    """Connecting to database on startup"""
    await database.connect()

async def disconnect_db():
    """Disconnecting to database on shutdown"""
    await database.disconnect()

def create_tables():
    """Creating tables in database"""
    metadata.create_all(engine)
    print("Created Successfully")

# create_tables()