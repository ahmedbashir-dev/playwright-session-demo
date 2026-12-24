import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    BASE_URL = os.getenv("BASE_URL", "https://www.saucedemo.com")
    STANDARD_USER = os.getenv("STANDARD_USER", "standard_user")
    STANDARD_PASSWORD = os.getenv("STANDARD_PASSWORD", "secret_sauce")


config = Config()
