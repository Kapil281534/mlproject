import os
import sys
from src.mlproject.logger import logging
from src.mlproject.exceptions import CustomException
import pandas as pd
import pymysql
from dotenv import load_dotenv


load_dotenv()  # Load environment variables from .env file

host = os.getenv("host")
user = os.getenv("user")
password = os.getenv("password")
db = os.getenv("db")


def read_sql_data():
    logging.info("Reading data from MySQL database")
    try:
        mydb = pymysql.connect(host=host, user=user, password=password, db=db)
        logging.info("Connection to MySQL database established successfully",mydb)
        df = pd.read_sql_query("SELECT * FROM students",mydb)
        print(df.head())

        return df

    except Exception as ex:
        raise CustomException(ex)