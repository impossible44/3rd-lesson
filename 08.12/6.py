import requests
import logging

logging.basicConfig(level=logging.DEBUG)
logger=logging.getLogger('urllib')
logger.setLevel(logging.DEBUG)
response=requests.get('https://ya.ru')
logger.info(f"Request URL {response.request.url}")
logger.info(f"Response headers: {response.headers}")