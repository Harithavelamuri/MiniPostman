from api.request_handler import (
    send_get_request,
    send_post_request,
    send_delete_request,
    send_put_request
)

from utils.validator import validate_url
from utils.input_helper import get_query_parameters, get_headers
from database.db import create_database, get_request_history

create_database()

while True:

    print("\n===== MINI POSTMAN =====")
    print("1. GET Request")
    print("2. POST Request")
    print("3. DELETE Request")
    print("4. PUT Request")
    print("5. View Request History")
    print("6. Exit")

    choice = input("\nChoose an option: ")

    # GET
    if choice == "1":

        url = input("Enter URL: ")

        if not validate_url(url):
            print("Invalid URL")
            continue

        params = get_query_parameters()
        headers = get_headers()

        send_get_request(
            url,
            params=params,
            headers=headers
        )

    # POST
    elif choice == "2":

        url = input("Enter URL: ")

        if not validate_url(url):
            print("Invalid URL")
            continue

        name = input("Enter name: ")
        email = input("Enter email: ")

        data = {
            "name": name,
            "email": email
        }

        params = get_query_parameters()
        headers = get_headers()

        send_post_request(
            url,
            data,
            params=params,
            headers=headers
        )

    # DELETE
    elif choice == "3":

        url = input("Enter URL: ")

        if not validate_url(url):
            print("Invalid URL")
            continue

        params = get_query_parameters()
        headers = get_headers()

        send_delete_request(
            url,
            params=params,
            headers=headers
        )

    # PUT
    elif choice == "4":

        url = input("Enter URL: ")

        if not validate_url(url):
            print("Invalid URL")
            continue

        title = input("Enter title: ")
        body = input("Enter body: ")

        data = {
            "title": title,
            "body": body
        }

        params = get_query_parameters()
        headers = get_headers()

        send_put_request(
            url,
            data,
            params=params,
            headers=headers
        )

    # HISTORY
    elif choice == "5":

        history = get_request_history()

        print("\n===== REQUEST HISTORY =====")

        if not history:
            print("No requests found.")

        else:
            for request in history:
                print(
                    "ID:", request[0],
                    "| Method:", request[1],
                    "| URL:", request[2],
                    "| Status:", request[3]
                )

    # EXIT
    elif choice == "6":

        print("\nThank you for using Mini Postman!")
        break

    else:

        print("Invalid choice. Please select 1-6.")