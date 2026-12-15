import os
from pathlib import Path
from typing import Annotated
import mysql.connector
from dotenv import load_dotenv
from fastapi import Depends, HTTPException
from mysql.connector import Error, MySQLConnection

env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(env_path)

def get_db():
    try:
        connection = mysql.connector.connect(
            host=os.getenv("DB_HOST", "localhost"),
            port=int(os.getenv("DB_PORT") or "3306"),
            user=os.getenv("DB_USER", "root"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME"),
            use_pure=True
        )

    except (Error, KeyError, ValueError, TypeError) as exc:
        raise HTTPException(
            status_code=503,
            detail="Could not connect to MySQL"
        ) from exc

    try:
        yield connection
    finally:
        connection.close()

Database = Annotated[MySQLConnection, Depends(get_db)]
print(Database)