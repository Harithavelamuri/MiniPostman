# Mini Postman

A Python-based command-line API testing tool inspired by Postman.

Mini Postman allows users to send HTTP requests, view responses, store request history, and handle common request errors directly from the terminal.

## Features

- GET requests
- POST requests
- PUT requests
- DELETE requests
- Query parameter support
- Custom HTTP headers
- URL validation
- HTTP status code handling
- Request response time measurement
- Request history stored in SQLite
- Application logging
- Error handling
- Automated testing with pytest

## Technologies Used

- Python 3
- Requests
- SQLite
- Pytest
- Logging
- JSON
- REST APIs

## Project Structure

```text
MiniPostman/
│
├── api/
│   └── request_handler.py
│
├── database/
│   └── db.py
│
├── utils/
│   ├── input_helper.py
│   ├── logger.py
│   └── validator.py
│
├── tests/
│   ├── test_request_handler.py
│   └── test_validator.py
│
├── app.py
├── requirements.txt
├── README.md
└── requests.db