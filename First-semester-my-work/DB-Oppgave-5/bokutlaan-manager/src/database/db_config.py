import os

DATABASE_URI = os.getenv('DATABASE_URI', 'sqlite:///bokutlaan.db')

def get_db_config():
    return {
        'SQLALCHEMY_DATABASE_URI': DATABASE_URI,
        'SQLALCHEMY_TRACK_MODIFICATIONS': False
    }