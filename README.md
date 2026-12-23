# 🚀 Full Stack Development with FastAPI

Welcome to my FastAPI learning repository..

This repository documents my practical learning journey in Python
Full Stack Development at Codegnan IT Solutions, Visakhapatnam.

It covers modern backend development, REST APIs, database
connectivity, user authentication and frontend integration
using Python, FastAPI, MySQL and React.

**Learn the concept. Implement the logic. Test the functionality.
Build real-world applications.**

---

## 📚 FastAPI Learning Journey

| Topic | Concepts Covered |
|-------|------------------|
| FastAPI Fundamentals | Introduction to FastAPI, Synchronous and Asynchronous Programming |
| Data Validation | Pydantic Models, Request and Response Models |
| CRUD Operations | Create, Read, Update and Delete Operations |
| Advanced API Operations | Product Search, Filtering, Sorting and Pagination |
| HTTP Methods | GET, POST, PUT, PATCH and DELETE |
| API Development | Routing, Path Parameters, Query Parameters and Exception Handling |

## 🧠 Concepts Implemented

- REST API architecture
- HTTP methods and status codes
- Routing, path parameters and query parameters
- Request and response models
- Python type hints and Pydantic validation
- CRUD operations and exception handling
- Swagger UI and ReDoc
- Synchronous and asynchronous programming
- Searching, filtering, sorting and pagination
- APIRouter and dependency injection
- MySQL database connectivity
- Database transactions
- User registration and login
- Password hashing and email OTP verification
- Environment variables and CORS configuration
- React components, hooks and state management
- Frontend and backend API integration

---

## 🛒 Classroom Project — ShopEase

[Explore ShopEase](./E-Commerce-React-App)

ShopEase is a full-stack e-commerce application being developed
progressively during classroom sessions using React, FastAPI
and MySQL.

The project demonstrates how frontend, backend and database
components communicate to implement application functionality.

### Authentication

- User registration and login
- User logout
- Password hashing using Pwdlib
- Email OTP generation and verification
- SMTP email integration
- Input validation
- Protected frontend routes

### Product Management

- Product catalogue
- Product details
- Product retrieval using REST APIs
- MySQL product database
- Add and edit product interfaces
- Reusable product components

### Wishlist Management

- Add products to wishlist
- Remove products from wishlist
- State management using Redux Toolkit

### Backend Development

- Modular FastAPI application structure
- Authentication router
- MySQL database connection
- Database health check
- Exception handling
- Environment-based configuration
- CORS configuration

---

## 🧰 Technology Stack & Tools

| Technology / Tool | Purpose |
|-------------------|---------|
| Python | Backend programming |
| FastAPI | REST API development |
| Uvicorn | ASGI application server |
| Pydantic | Data validation and serialization |
| MySQL | Relational database |
| MySQL Connector | Python and MySQL integration |
| Pwdlib | Password hashing |
| SMTP | Email OTP verification |
| React | Frontend development |
| JavaScript | Frontend programming |
| HTML & CSS | User interface development |
| Redux Toolkit | State management |
| React Router | Application routing |
| Axios | API communication |
| Vite | Frontend development server |
| Swagger UI | API documentation and testing |
| VS Code | Code development |
| MySQL Workbench | Database management |
| Git & GitHub | Version control |

---

## 📂 Repository Structure

```text
FastAPI_06/
│
├── day1/
│   └── day1.py
├── day2/
│   └── day2.py
├── day4/
│   └── day4.py
├── day5/
│   └── day5.py
│
└── E-Commerce-React-App/
    ├── backend/
    │   └── app/
    │       ├── routers/
    │       │   └── auth.py
    │       ├── database.py
    │       ├── image_products.py
    │       └── main.py
    ├── src/
    │   ├── app/
    │   ├── assets/
    │   ├── components/
    │   ├── features/
    │   ├── pages/
    │   ├── routes/
    │   └── services/
    ├── public/
    ├── shopEase.sql
    └── package.json
```

---

## ⚙️ Getting Started

### Clone the Repository

```bash
git clone https://github.com/saratchand7/FastAPI_06.git
cd FastAPI_06
```

### Create a Virtual Environment

```bash
python -m venv sarat
```

### Activate the Virtual Environment

Windows:

```powershell
.\sarat\Scripts\activate
```

### Install Backend Dependencies

```bash
python -m pip install fastapi uvicorn pydantic mysql-connector-python python-dotenv "pwdlib[argon2]" email-validator
```

### Run a FastAPI Practice Application

```bash
cd day1
python -m uvicorn day1:app --reload
```

Replace the filename and directory according to the
practice module you want to execute.

---

## 🚀 Running ShopEase

### Backend

Configure the MySQL database, required authentication tables
and local environment variables before starting the backend.

From the repository root:

```bash
cd E-Commerce-React-App/backend/app
python -m uvicorn main:app --reload --port 8000
```

### Frontend

Open a separate terminal from the repository root:

```bash
cd E-Commerce-React-App
npm install
npm run dev
```

### Application URLs

| URL | Purpose |
|-----|---------|
| http://localhost:5173 | React Frontend |
| http://localhost:8000/docs | Swagger UI |
| http://localhost:8000/redoc | API Documentation |
| http://localhost:8000/openapi.json | OpenAPI Specification |
| http://localhost:8000/health/db | Database Health Check |

---

## 🔗 API Endpoints — ShopEase

| Method | Endpoint | Purpose |
|--------|----------|---------|
| POST | `/auth/register` | User registration |
| POST | `/auth/login` | User login |
| POST | `/auth/send-otp` | Send email OTP |
| POST | `/auth/verify-otp` | Verify email OTP |
| GET | `/products` | Retrieve products |
| GET | `/products/{product_id}` | Retrieve product details |
| GET | `/health/db` | Database connectivity check |
| GET | `/test-db` | Test database connection |

---

## 🔐 Environment Configuration

Database credentials, OTP secrets and SMTP credentials
are managed using environment variables.

Sensitive information should not be committed to GitHub.

---

## 🎯 Learning Objectives

- Understand modern full stack application architecture.
- Develop and validate REST APIs independently.
- Build database-driven applications using MySQL.
- Understand user authentication and password security.
- Integrate React frontend applications with FastAPI.
- Improve debugging and problem-solving skills.
- Maintain clean and modular application code.
- Apply classroom concepts to practical applications.

---

## 👨‍💻 About Me

**Chintala Sarat Chand**

MCA Graduate | Python Full Stack Developer Trainee

Codegnan IT Solutions, Visakhapatnam.

Passionate about software development, backend engineering,
REST APIs and building real-world full stack applications.

🔗 GitHub: [saratchand7](https://github.com/saratchand7)

---

## ⭐ My Learning Journey

This repository reflects my continuous learning, practical
implementation and progress in Python Full Stack Development.

I believe in understanding every concept, implementing it
independently and improving my skills through hands-on projects.

**Learn. Practise. Build. Debug. Improve.**

Happy Coding! 🚀
