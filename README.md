# Fastapi-react-product-management
FastAPI and React-based Product Management Application
# Product Management Application

A full-stack Product Management Application built using **FastAPI, React.js, and PostgreSQL**.

## Technologies Used

**Backend**
- Python
- FastAPI
- SQLAlchemy
- PostgreSQL
- Pydantic

**Frontend**
- React.js
- JavaScript
- Axios
- CSS

## Features

- Add new products
- View all products
- Update product details
- Delete products
- Search and filter products
- REST API integration
- PostgreSQL database integration

## Project Structure

```text
project/
│
├── main.py
├── config.py
├── database_model.py
├── requirements.txt
├── .env.example
├── virtual/
│
├── frontend/
│   ├── public/
│   ├── src/
│   └── package.json
│
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
cd YOUR_PROJECT_FOLDER
```

### 2. Backend Setup

Create and activate a virtual environment:

```bash
python -m venv virtual
.\virtual\Scripts\activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

### 3. Environment Configuration

Create a `.env` file in the project root directory and configure your PostgreSQL credentials:

```env
DB_USER=your_username
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
DB_NAME=your_database
```

Never upload your actual `.env` file or database credentials to GitHub.

### 4. Run the Backend

```bash
uvicorn main:app --reload
```

Backend: http://localhost:8000

API Documentation: http://localhost:8000/docs

### 5. Run the Frontend

Open another terminal:

```bash
cd frontend
npm install
npm start
```

Frontend: http://localhost:3000

## Future Improvements

- User authentication
- Product categories
- Pagination and sorting
- Deployment

## Author

**Jinugu Adithya Prasanna Koti Reddy**

GitHub: [Adithya9856](https://github.com/Adithya9856)
