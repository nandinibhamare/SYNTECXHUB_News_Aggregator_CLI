from utils.retry_handler import make_request

response = make_request(
    "https://www.google.com"
)

if response:
    print("Status Code :", response.status_code)
else:
    print("Request Failed")