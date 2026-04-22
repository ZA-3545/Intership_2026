import requests, status
import logging
from datetime import datetime

logging.basicConfig(
    filename="api_debuging.log",
    filemode="a",
    format="%(asctime)s - %(levelname)s - %(message)s",
    level=logging.DEBUG
)

payload={
    "userId": 1,
    "id": 1,
    "title": "at nam consequatur ea labore ea harum",
    "body":"body of get api"
}

try:
    response=requests.post("https://jsonplaceholder.typicode.com/posts",json=payload)
    logging.info(f"Response: {response.json()} | Status: {response.status_code}")
    if response.status_code == 201:
        logging.info(f"user created successfully")    
    else:
        logging.error("Not Found")
except Exception as e:
    logging.error(f"user not create {e} ")    
    


try:
    response=requests.get("https://jsonplaceholder.typicode.com/posts")
    logging.info(f" Response: {response.json()} | Status : {response.status_code}")
    if response.status_code == 201:
        logging.info(f"user data get ")    
    else:
        logging.error("Not Found")
except Exception as e:
    logging.error(f"data cannot get {e}")



try:
    response=requests.patch("https://jsonplaceholder.typicode.com/posts/1",json={"title":"updated title "})
    logging.info(f" Response : {response.json()} | Status {response.status_code}")
    if response.status_code == 201:
        logging.info(f"user data updated successfully")    
    else:
        logging.error("Not Found")
except Exception as e:
    logging.error(f"do not update {e}")

try:
    response=requests.delete("https://jsonplaceholder.typicode.com/posts/1")
    logging.info(f"Status  {response.status_code} ")
    if response.status_code == 201:
        logging.info(f"user deleted successfully ")    
    else:
        logging.error("Not Found")
except Exception as e:
    logging.error(f"cannot deleted {e}")

