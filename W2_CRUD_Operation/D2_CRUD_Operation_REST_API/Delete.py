import requests
import app_logging
import logging

def delete_data(id):
    try:
        response=requests.delete(f"http://localhost:8000/student?id={id}")
        if response.status_code == 200:
            logging.info(f"data deleted successfully")
        elif response.status_code == 401:
            logging.error(f"user not found")
        else:
            logging.warning(f"something get wrong")
    except Exception as e:
        logging.error(f"Not found {e}")

if __name__ == "__main__":
    delete_data(1)