"""Helpers for connecting to the MongoDB CMDB database."""

from __future__ import annotations

import os

from pymongo import MongoClient
from pymongo.database import Database


DEFAULT_URI = "mongodb://127.0.0.1:27017/"
DEFAULT_DB_NAME = "cmdb_final"


def get_database() -> Database:
    """Return a MongoDB Database object for the CMDB final project."""

    mongo_uri = os.getenv("CMDB_MONGO_URI", DEFAULT_URI)
    database_name = os.getenv("CMDB_MONGO_DB", DEFAULT_DB_NAME)

    client = MongoClient(mongo_uri)
    return client[database_name]
