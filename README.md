# 🚀 Mini Postman – Python API Testing Tool

A command-line API testing tool built with Python that allows users to send and test HTTP requests such as GET, POST, PUT, and DELETE.

## 📌 Features

- ✅ GET API requests
- ✅ POST API requests
- ✅ PUT API requests
- ✅ DELETE API requests
- ✅ Query parameter support
- ✅ Custom HTTP headers
- ✅ Response status code display
- ✅ Response time measurement
- ✅ Request history using SQLite
- ✅ Request and error logging
- ✅ URL validation
- ✅ Automated testing using Pytest
- ✅ Exception handling for failed requests

## 🛠️ Technologies Used

- Python 3
- Requests
- SQLite
- Pytest
- Git & GitHub

## 📂 Project Structure

```text
MiniPostman/
│
├── api/
│   └── request_handler.py
│
├── database/
│   └── db.py
│
├── models/
│   └── request_model.py
│
├── tests/
│   ├── test_request_handler.py
│   └── test_validator.py
│
├── utils/
│   ├── input_helper.py
│   ├── logger.py
│   └── validator.py
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore