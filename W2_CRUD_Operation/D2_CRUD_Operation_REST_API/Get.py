import requests
import logging
import app_logging

def get_Data():
    try:
        response=requests.get("http://localhost:8000/students")
        if response.status_code == 200:
            logging.info(f"Data get successfully | Response {response.json()}")
        elif response.status_code == 404:
            logging.error(f"Not found")
        else:
            logging.warning(f"something get wrong")
    except Exception as e:
        logging.error(f"Data not get {e}")

if __name__ == "__main__":
    get_Data()