# Legal Intel Backend

A FastAPI-based backend service for the Legal Intel platform that provides document processing, metadata extraction, natural language querying, and analytics capabilities.

[![FastAPI](https://img.shields.io/badge/FastAPI-0.104-009688.svg)](https://fastapi.tiangolo.com/)
[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![SQLite](https://img.shields.io/badge/SQLite-3.0-003B57.svg)](https://www.sqlite.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

## 🚀 Overview

Legal Intel Backend delivers robust document processing and analytics through a high-performance REST API. Built with FastAPI and SQLAlchemy, it provides intelligent document analysis, metadata extraction, and natural language querying capabilities for enterprise legal document management.

## ✨ Features

- **Document Upload & Processing**: Support for PDF and DOCX files
- **Metadata Extraction**: Automatic extraction of agreement types, jurisdictions, industries, and geography
- **Natural Language Querying**: Query documents using natural language
- **Dashboard Analytics**: Aggregated statistics and insights
- **RESTful API**: Clean, documented API endpoints
- **SQLite Database**: Lightweight, portable database storage

## 🛠️ Tech Stack

- **Framework**: FastAPI
- **Database**: SQLite with SQLAlchemy ORM
- **Document Processing**: PyPDF2, python-docx
- **API Documentation**: Automatic OpenAPI/Swagger docs
- **Validation**: Pydantic models

## 📋 Prerequisites

- Python 3.8+
- pip (Python package installer)

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone <repository-url>
cd legal-intel-backend
```

### Environment Setup

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

### Dependencies

```bash
pip install -r requirements.txt
```

### Configuration

Create a `.env` file in the backend directory (optional):

```env
DATABASE_URL=sqlite:///./legal_intel.db
DEBUG=True
HOST=0.0.0.0
PORT=8000
```

### Running the Application

```bash
# Development mode
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Production mode
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

The API will be available at: `http://localhost:8000`

## 📚 API Documentation

Interactive documentation available at:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🔌 API Endpoints

### Document Upload
```http
POST /upload
Content-Type: multipart/form-data
```

**Response:**
```json
{
  "message": "Documents uploaded successfully",
  "processed_count": 3,
  "documents": [
    {
      "id": 1,
      "filename": "nda_techcorp_dubai.pdf",
      "agreement_type": "NDA",
      "governing_law": "UAE",
      "geography": "Middle East",
      "industry": "Technology"
    }
  ]
}
```

### Natural Language Query
```http
POST /query
Content-Type: application/json

{
  "query": "Show me all UAE agreements"
}
```

**Response:**
```json
{
  "results": [
    {
      "id": 1,
      "filename": "nda_techcorp_dubai.pdf",
      "agreement_type": "NDA",
      "governing_law": "UAE",
      "geography": "Middle East",
      "industry": "Technology"
    }
  ],
  "total_count": 1
}
```

### Dashboard Analytics
```http
GET /dashboard
```

**Response:**
```json
{
  "agreement_types": {
    "NDA": 2,
    "MSA": 2,
    "Franchise Agreement": 1
  },
  "jurisdictions": {
    "UAE": 3,
    "UK": 2,
    "Delaware": 1
  },
  "industries": {
    "Technology": 3,
    "Healthcare": 2,
    "Oil & Gas": 1
  },
  "geographies": {
    "Middle East": 3,
    "Europe": 2,
    "North America": 5
  },
  "recent_documents": [
    {
      "id": 1,
      "filename": "nda_techcorp_dubai.pdf",
      "agreement_type": "NDA",
      "governing_law": "UAE",
      "created_at": "2024-01-15T10:30:00"
    }
  ]
}
```

### Document Listing
```http
GET /documents
```

**Response:**
```json
{
  "documents": [
    {
      "id": 1,
      "filename": "nda_techcorp_dubai.pdf",
      "agreement_type": "NDA",
      "governing_law": "UAE",
      "geography": "Middle East",
      "industry": "Technology",
      "created_at": "2024-01-15T10:30:00"
    }
  ],
  "total_count": 1
}
```

## 📁 Project Architecture

```
legal-intel-backend/
├── app/
│   ├── __init__.py
│   ├── main.py                 # FastAPI application entry point
│   ├── database.py             # Database configuration
│   ├── models/
│   │   ├── __init__.py
│   │   └── document.py         # SQLAlchemy models
│   ├── services/
│   │   ├── __init__.py
│   │   ├── document_processor.py    # Document processing logic
│   │   ├── metadata_extractor.py    # Metadata extraction
│   │   └── query_handler.py         # Query processing
│   └── routes/
│       ├── __init__.py
│       ├── upload.py           # Upload endpoints
│       ├── query.py            # Query endpoints
│       └── dashboard.py        # Dashboard endpoints
├── tests/                      # Test files
├── requirements.txt            # Python dependencies
├── legal_intel.db             # SQLite database (created automatically)
└── README.md                  # This file
```

## 🧪 Testing

### Test Execution

```bash
# Activate virtual environment
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows

# Run test suite
python -m pytest tests/
```

### API Testing

```bash
# Test upload endpoint
curl -X POST "http://localhost:8000/upload" \
  -H "accept: application/json" \
  -H "Content-Type: multipart/form-data" \
  -F "files=@test_documents/batch_1/nda_techcorp_dubai.pdf"

# Test query endpoint
curl -X POST "http://localhost:8000/query" \
  -H "accept: application/json" \
  -H "Content-Type: application/json" \
  -d '{"query": "Show me all UAE agreements"}'

# Test dashboard endpoint
curl -X GET "http://localhost:8000/dashboard" \
  -H "accept: application/json"
```

## 💻 Development Workflow

### Feature Development

1. **New Models**: Add to `app/models/`
2. **New Services**: Add to `app/services/`
3. **New Routes**: Add to `app/routes/`
4. **Update Dependencies**: Add to `requirements.txt`

### Database Management

```bash
# The database is automatically created on first run
# For schema changes, update the models and restart the application
```

## 🚀 Production Deployment

### Gunicorn Deployment (Linux/macOS)

```bash
pip install gunicorn
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

### Docker Deployment

```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

## 🐛 Troubleshooting

### Common Development Issues

**Port Conflicts**
```bash
# Find process using port 8000
lsof -i :8000  # macOS/Linux
netstat -ano | findstr :8000  # Windows

# Use alternative port
uvicorn app.main:app --port 8001
```

**Import Errors**
```bash
# Ensure correct directory
cd legal-intel-backend

# Reinstall dependencies
pip install -r requirements.txt
```

**Database Issues**
```bash
# Remove database file to start fresh
rm legal_intel.db
# Restart the application
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License.