import os
from datetime import timedelta
from flask_caching import Cache

base_dir = os.path.abspath(os.path.dirname(__file__))

cache = Cache()

class Config:
    SQLALCHEMY_DATABASE_URI = "sqlite:///" + os.path.join(base_dir, "database.sqlite3")
    SECRET_KEY = "saket-mad2-project-secret"
    JWT_SECRET_KEY = "saket-mad2-project-secret"
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=12)

    # Redis Cache
    CACHE_TYPE = "RedisCache"
    CACHE_REDIS_HOST = "localhost"
    CACHE_REDIS_PORT = 6379 
    CACHE_REDIS_DB = 0
    CACHE_DEFAULT_TIMEOUT = 300
    CACHE_REDIS_URL = "redis://localhost:6379/0"

    # Celery
    #CELERY_BROKER_URL='redis://localhost:6379/0'
    #CELERY_RESULT_BACKEND='redis://localhost:6379/0'