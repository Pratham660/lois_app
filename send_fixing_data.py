import requests

requests.post(
    "http://localhost:8000/send_value",
    json={"value": 7}
)
