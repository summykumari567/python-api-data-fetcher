# 🚀 User Data Fetcher (Python Project)

## 📌 Overview

This project fetches user data from a public API, processes it, and stores it in a SQLite database.

It demonstrates real-world backend concepts like API handling, database operations, error handling, and clean architecture.

---

## 🧠 Features

* Fetch data from REST API
* Store data in SQLite database
* Prevent duplicate entries
* Retry mechanism for API failures
* Logging for debugging
* Memory-efficient data processing using generators

---

## 🛠️ Tech Stack

* Python
* requests
* sqlite3
* dataclasses
* logging

---

## 📂 Project Structure

```
user-data-project/
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ▶️ How to Run

### 1. Clone repository

```
git clone https://github.com/summykumari567/user-data-project.git
cd user-data-project
```

### 2. Install dependencies

```
pip install -r requirements.txt
```

### 3. Run the project

```
python app.py
```

---

## 📊 Example Output

```
{'id': 1, 'name': 'Leanne Graham', 'email': '...'}
```

---

## 💡 Concepts Used

* OOP (Classes, methods)
* Decorators (retry logic)
* Exception handling
* SQLite database operations
* Generators (yield)
* API integration

---

## 🚀 Future Improvements

* Convert to FastAPI backend
* Add async support
* Add caching (Redis)
* Deploy on cloud

---

## 👩‍💻 Author

Summy Kumari
