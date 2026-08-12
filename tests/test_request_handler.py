import requests

from unittest.mock import patch, Mock

from api.request_handler import (
    send_get_request,
    send_post_request,
    send_delete_request,
    send_put_request
)


# ============================================================
# GET TEST
# ============================================================

@patch("api.request_handler.requests.get")
def test_get_request(mock_get):

    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.url = "https://example.com"
    mock_response.text = '{"message": "success"}'

    mock_get.return_value = mock_response

    send_get_request("https://example.com")

    mock_get.assert_called_once()


# ============================================================
# POST TEST
# ============================================================

@patch("api.request_handler.requests.post")
def test_post_request(mock_post):

    mock_response = Mock()
    mock_response.status_code = 201
    mock_response.url = "https://example.com"
    mock_response.text = '{"id": 1}'

    mock_post.return_value = mock_response

    data = {
        "name": "Haritha",
        "email": "haritha@example.com"
    }

    send_post_request(
        "https://example.com",
        data
    )

    mock_post.assert_called_once()


# ============================================================
# DELETE TEST
# ============================================================

@patch("api.request_handler.requests.delete")
def test_delete_request(mock_delete):

    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.url = "https://example.com"
    mock_response.text = "{}"

    mock_delete.return_value = mock_response

    send_delete_request("https://example.com")

    mock_delete.assert_called_once()


# ============================================================
# PUT TEST
# ============================================================

@patch("api.request_handler.requests.put")
def test_put_request(mock_put):

    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.url = "https://example.com"
    mock_response.text = '{"updated": true}'

    mock_put.return_value = mock_response

    data = {
        "title": "Updated Post",
        "body": "This post was updated using Mini Postman"
    }

    send_put_request(
        "https://example.com",
        data
    )

    mock_put.assert_called_once()


# ============================================================
# ERROR HANDLING TESTS
# ============================================================

@patch("api.request_handler.requests.get")
def test_get_timeout(mock_get):

    mock_get.side_effect = requests.exceptions.Timeout()

    send_get_request("https://example.com")

    mock_get.assert_called_once()


@patch("api.request_handler.requests.get")
def test_get_connection_error(mock_get):

    mock_get.side_effect = requests.exceptions.ConnectionError()

    send_get_request("https://example.com")

    mock_get.assert_called_once()


@patch("api.request_handler.requests.get")
def test_get_404_response(mock_get):

    mock_response = Mock()
    mock_response.status_code = 404
    mock_response.url = "https://example.com/not-found"
    mock_response.text = '{"error": "Not Found"}'

    mock_get.return_value = mock_response

    send_get_request("https://example.com/not-found")

    mock_get.assert_called_once()


@patch("api.request_handler.requests.get")
def test_get_500_response(mock_get):

    mock_response = Mock()
    mock_response.status_code = 500
    mock_response.url = "https://example.com/server-error"
    mock_response.text = '{"error": "Server Error"}'

    mock_get.return_value = mock_response

    send_get_request("https://example.com/server-error")

    mock_get.assert_called_once()