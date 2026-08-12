def get_query_parameters():
    params = {}

    add_params = input("Add query parameters? (y/n): ").lower()

    while add_params == "y":

        key = input("Parameter name: ")
        value = input("Parameter value: ")

        params[key] = value

        add_params = input("Add another parameter? (y/n): ").lower()

    return params


def get_headers():
    headers = {}

    add_headers = input("Add custom header? (y/n): ").lower()

    while add_headers == "y":

        key = input("Header name: ")
        value = input("Header value: ")

        headers[key] = value

        add_headers = input("Add another header? (y/n): ").lower()

    return headers