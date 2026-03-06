import os

URI = f"mongodb://avishai:12345@{os.getenv('MONGO_HOST', 'localhost')}:27017/?authSource=admin"


USERNAME_MIN_LENGTH = 3
USERNAME_MIN_DIGITS = 2

USER = "avishai"
PASSWORD = "12345"