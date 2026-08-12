import requests
import time

from database.db import save_request
from utils.logger import log_request, log_error


def handle_response(method, response, start_time):
    response_time = time.time() - start_time

    print("=" * 60)
    print("Status Code   :", response.status_code)
    print("Response Time :", round(response_time, 3), "seconds")
    print("=" * 60)

    if 200 <= response.status_code < 300:
        print(response.text)

    elif response.status_code == 400:
        print("Bad Request: Please check the request data.")

    elif response.status_code == 401:
        print("Unauthorized: Authentication is required.")

    elif response.status_code == 403:
        print("Forbidden: You do not have permission.")

    elif response.status_code == 404:
        print("Not Found: The requested resource does not exist.")

    elif 500 <= response.status_code < 600:
        print("Server Error: The server encountered a problem.")

    else:
        print("HTTP Error:", response.status_code)
        print(response.text)

    save_request(
        method,
        response.url,
        response.status_code
    )

    log_request(
        method,
        response.url,
        response.status_code
    )


def handle_request_error(method, url, error):
    print("=" * 60)
    print("Request Failed")
    print("=" * 60)

    if isinstance(error, requests.exceptions.Timeout):
        print("Error: Request timed out.")

    elif isinstance(error, requests.exceptions.ConnectionError):
        print("Error: Unable to connect to the server.")

    elif isinstance(error, requests.exceptions.InvalidURL):
        print("Error: Invalid URL.")

    else:
        print("Error:", error)

    log_error(
        method,
        url,
        error
    )


def send_get_request(url, params=None, headers=None):
    try:
        start_time = time.time()

        response = requests.get(
            url,
            params=params,
            headers=headers,
            timeout=10
        )

        handle_response(
            "GET",
            response,
            start_time
        )

    except requests.exceptions.RequestException as error:

        handle_request_error(
            "GET",
            url,
            error
        )


def send_post_request(url, data, params=None, headers=None):
    try:
        start_time = time.time()

        response = requests.post(
            url,
            json=data,
            params=params,
            headers=headers,
            timeout=10
        )

        handle_response(
            "POST",
            response,
            start_time
        )

    except requests.exceptions.RequestException as error:

        handle_request_error(
            "POST",
            url,
            error
        )


def send_delete_request(url, params=None, headers=None):
    try:
        start_time = time.time()

        response = requests.delete(
            url,
            params=params,
            headers=headers,
            timeout=10
        )

        handle_response(
            "DELETE",
            response,
            start_time
        )

    except requests.exceptions.RequestException as error:

        handle_request_error(
            "DELETE",
            url,
            error
        )


def send_put_request(url, data, params=None, headers=None):
    try:
        start_time = time.time()

        response = requests.put(
            url,
            json=data,
            params=params,
            headers=headers,
            timeout=10
        )

        handle_response(
            "PUT",
            response,
            start_time
        )

    except requests.exceptions.RequestException as error:

        handle_request_error(
            "PUT",
            url,
            error
        )