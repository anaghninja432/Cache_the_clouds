import redis
from config import Config
import json

class RedisClient:
    def __init__(self):
        self.client=redis.StrictRedis(
            host=Config.REDIS_URL,
            port=Config.REDIS_PORT,
            # decode_response=True
        )
    def get_weather_cache(self,location):
    # return redis_client.get(location)
        data_json=self.client.get(location)
        if data_json:
            return json.loads(data_json)
        else:
            return None

    def set_weather_cache(self,location, data, expiration_time):
    # redis_client.set(location, data, ex=expiration_time)
        data_json=json.dumps(data)
        self.client.set(location, data_json, ex=expiration_time)