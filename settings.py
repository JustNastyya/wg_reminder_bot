import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    db_user = os.environ["POSTGRES_USER"]
    db_password = os.environ["POSTGRES_PASSWORD"]
    db_name = os.environ["POSTGRES_DB"]
    db_host = os.environ["POSTGRES_HOST"]
    
    bot_token = os.environ["BOT_TOKEN"]

