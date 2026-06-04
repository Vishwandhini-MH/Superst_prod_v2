import os
 
SECRET_KEY = os.environ["SUPERSET_SECRET_KEY"]
SQLALCHEMY_DATABASE_URI = os.environ["SUPERSET_METADATA_DB_URI"]
 
CACHE_CONFIG = {
    "CACHE_TYPE": "RedisCache",
    "CACHE_DEFAULT_TIMEOUT": 300,
    "CACHE_KEY_PREFIX": "superset_",
    "CACHE_REDIS_URL": os.environ["REDIS_URL"],
}
 
DATA_CACHE_CONFIG = CACHE_CONFIG
 
class CeleryConfig:
    broker_url = os.environ["REDIS_URL"]
    result_backend = os.environ["REDIS_URL"]
 
CELERY_CONFIG = CeleryConfig
 
ENABLE_PROXY_FIX = True
SESSION_COOKIE_HTTPONLY = True
SESSION_COOKIE_SAMESITE = "Lax"
SESSION_COOKIE_SECURE = False