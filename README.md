# Terrorism Network Investigation System

## Overview

The **Terrorism Network Investigation System** is a web-based application developed using **Python Flask** that helps investigators analyze relationships between suspects in a network.

The system builds a network graph of connections between individuals and performs analysis to identify:

* The **Mastermind** (most connected suspect)
* **Accomplices**
* **Terror cells (groups)**
* **Isolated suspects**
* **Cross-linked cells**

This tool demonstrates how **graph analysis techniques** can assist in criminal network investigation.

---

## Features

* User **Login and Signup system**
* Secure password storage using hashing
* **Network analysis of suspects**
* Identify **mastermind of the network**
* Detect **terror cells**
* Find **accomplices and related suspects**
* Identify **isolated individuals**
* Detect **cross-links between cells**
* Investigation **report generation**

---

## Technologies Used

| Technology        | Purpose                  |
| ----------------- | ------------------------ |
| Python            | Backend programming      |
| Flask             | Web framework            |
| SQLite            | Database                 |
| HTML/CSS          | Frontend interface       |
| JavaScript        | Client-side interactions |
| Werkzeug Security | Password hashing         |

---

## Project Structure

```
project/
│
├── app.py              # Main Flask application
├── users.db            # SQLite database for user authentication
├── templates/
│   ├── login.html
│   └── index.html
│
└── static/
    ├── css
    └── js
```

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/terrorism-network-investigation.git
cd terrorism-network-investigation
```

### 2. Install Required Packages

```bash
pip install flask
```

### 3. Run the Application

```bash
python app.py
```

### 4. Open in Browser

```
http://127.0.0.1:5000
```

---

## How the System Works

### Step 1: Login / Signup

Users create an account or login securely.

### Step 2: Enter Network Connections

Example input:

```
A B
A C
B D
C D
E F
```

Each line represents a **connection between two suspects**.

### Step 3: Enter a Suspect Name

The system analyzes the network and generates a **detailed investigation report**.

---

## Example Output

The system generates:

* Mastermind: A
* Suspect Investigated: B
* Related Individuals: A, D
* Accomplices: C, D
* Terror Cells:
  Cell 1 → A, B, C, D
  Cell 2 → E, F
* Isolated Members: None

---

## Security Features

* Passwords are stored using **hashed encryption**
* Session-based authentication
* Secure cookie settings

---

## Learning Objectives

This project demonstrates:

* Graph-based network analysis
* Flask web development
* Database integration with SQLite
* Secure authentication systems
* Real-world application of algorithms

---

## Future Improvements

* Visualization of the network graph
* Use of **Graph libraries (NetworkX)**
* Role-based investigator access
* Export investigation reports (PDF)
* Integration with real intelligence datasets

---

## Author

**Vamsi Krishna Jami**

Computer Science Student
Interested in **Data Science, Algorithms, and Security Systems**

---

## License

This project is for **educational purposes only**.
