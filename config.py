import os

class Config:
    VISUAL_CROSSING_API_KEY = os.environ.get('VISUAL_CROSSING API_KEY','L8GF4VFS37WHGKTDWVBT8FEQL')
    REDIS_URL = os.environ.get('REDIS_URL',"localhost")
    REDIS_PORT = os.environ.get('REDIS_PORT',6379)
    CACHE_EXPIRATION = 5000