import requests
import app_logging
import logging

# payload={
#     "user_id" : 1,
#     "title" : "tile of post api"
# }
payload = {
    "name": "Ahmed"
}

def Post_data(pay):
    try:
        response=requests.post("http://localhost:8000/student", json = payload)
        if response.status_code == 201:
            logging.info(f"user create successfully | Response {response.json()}")
        elif response.status_code == 404:
            logging.error(f" Not found")
        else:
            logging.warning(f"Something get wrong")
    except Exception as e:
        logging.error(f"user not created {e}")

if __name__ == "__main__":
    Post_data(payload)

