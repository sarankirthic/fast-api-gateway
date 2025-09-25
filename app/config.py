import os


class Config:
    SECRET_KEY = "mysecretkeyisnotreallygood"
    JWT_ALGORITHM = os.getenv('JWT_ALGORITHM', 'HS256')
    ACCESS_TOKEN_EXPIRE_MINUTES = 30
    REDIS_URL = os.getenv('REDIS_URL', 'redis://localhost:6379/0')
