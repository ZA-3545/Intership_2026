import requests
import logging
import app_logging

payload={
    "name": "ALI"
}

def Patch_Data(updated_data, id):
    try:
        response=requests.patch(f"http://localhost:8000/students?id={id}", json=updated_data)
        if response.status_code == 200:
            logging.info(f"data updated successfully | Response {response.json()}")
        elif response.status_code == 404:
            logging.error(f"not found")
        else:
            logging.warning(f"something get wrong")
    except Exception as e:
        logging.error(f"data not updated {e}")

if __name__ == "__main__":
    Patch_Data(payload, 201)