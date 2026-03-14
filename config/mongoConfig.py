import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

def connectDB():
    try:
        connection_string = os.getenv("MONGO_URI")
        client = MongoClient(connection_string)

        client.server_info()

        print("MongoDB Connected", client .HOST)

        return client
    except Exception as e:
        print("Connection Failed",e)