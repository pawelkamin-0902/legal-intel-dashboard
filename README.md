# Legal Intel Platform

> A comprehensive legal AI platform for document processing, metadata extraction, and intelligent querying with interactive dashboards.

[![FastAPI](https://img.shields.io/badge/FastAPI-0.68+-green.svg)](https://fastapi.tiangolo.com/)
[![React](https://img.shields.io/badge/React-18+-blue.svg)](https://reactjs.org/)
[![Python](https://img.shields.io/badge/Python-3.11+-yellow.svg)](https://python.org/)
[![TypeScript](https://img.shields.io/badge/TypeScript-4.9+-blue.svg)](https://typescriptlang.org/)

---

## 📖 Table of Contents

- [Overview](#overview)
- [System Requirements](#system-requirements)
- [Quick Start](#quick-start)
- [Detailed Setup](#detailed-setup)
- [Usage Guide](#usage-guide)
- [API Documentation](#api-documentation)
- [Testing](#testing)
- [Deployment](#deployment)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)

---

## 🎯 Overview

The Legal Intel Platform is a full-stack application that combines AI-powered document processing with intuitive data visualization. It enables legal professionals to:

- **Process Documents**: Upload PDF/DOCX files with automatic metadata extraction
- **Intelligent Search**: Query documents using natural language
- **Visual Analytics**: Monitor document patterns through interactive dashboards
- **Secure Access**: Role-based authentication and data protection

### Architecture

```mermaid
graph TB
    A[React Frontend] --> B[FastAPI Backend]
    B --> C[SQLite Database]
    B --> D[Document Processor]
    B --> E[Metadata Extractor]
    B --> F[Query Engine]
```

---

## 💻 System Requirements

### Minimum Requirements
- **Python**: 3.11 or higher
- **Node.js**: 16.0 or higher
- **RAM**: 4GB minimum, 8GB recommended
- **Storage**: 2GB free space
- **Browser**: Chrome 90+, Firefox 88+, Safari 14+

### Development Tools
- Git for version control
- Code editor (VS Code recommended)
- Terminal/Command Prompt

---

## ⚡ Quick Start

### Option 1: Automated Setup (Recommended)

**For macOS/Linux:**
```bash
# Clone repository
git clone https://github.com/pawelkamin-0902/legal-intel-dashboard
cd legal-intel-dashboard

# Run setup script
chmod +x setup.sh
./setup.sh
```

**For Windows:**
```batch
# Clone repository
git clone https://github.com/pawelkamin-0902/legal-intel-dashboard
cd legal-intel-dashboard

# Run setup script
setup.bat
```

### Option 2: Manual Setup

**Step 1: Backend Setup**
```bash
cd legal-intel-backend
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

**Step 2: Frontend Setup** (New Terminal)
```bash
cd legal-intel-frontend
npm install
npm start
```

**Step 3: Access Application**
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

---

## 🔧 Detailed Setup

### Backend Configuration

1. **Create Virtual Environment**
   ```bash
   cd legal-intel-backend
   python3 -m venv venv
   source venv/bin/activate
   ```

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Environment Variables** (Optional)
   ```bash
   # Create .env file
   DATABASE_URL=sqlite:///./legal_intel.db
   SECRET_KEY=your-secret-key-here
   DEBUG=True
   ```

4. **Start Server**
   ```bash
   # Development mode
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   
   # Production mode
   uvicorn app.main:app --host 0.0.0.0 --port 8000
   ```

### Frontend Configuration

1. **Install Dependencies**
   ```bash
   cd legal-intel-frontend
   npm install
   ```

2. **Environment Configuration**
   ```bash
   # Create .env.local file
   REACT_APP_API_URL=http://localhost:8000
   REACT_APP_ENV=development
   ```

3. **Start Development Server**
   ```bash
   npm start
   ```

---

## 📱 Usage Guide

### Authentication
- **Default Credentials:**
  - Email: `admin@example.com`
  - Password: `password123`

### Document Upload
1. Navigate to **Upload** section
2. Drag & drop files or click to browse
3. Supported formats: PDF, DOCX
4. Monitor upload progress
5. View extracted metadata

### Document Querying
1. Go to **Query** section
2. Enter natural language queries:
   - "Show me all UAE agreements"
   - "Find technology contracts from 2023"
   - "List NDAs in North America"
3. Filter and export results

### Dashboard Analytics
- View document statistics
- Analyze agreement types
- Monitor jurisdiction distribution
- Track industry patterns

---

## 🔌 API Documentation

### Core Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/upload` | Upload documents |
| `POST` | `/query` | Natural language search |
| `GET` | `/dashboard` | Analytics data |
| `GET` | `/documents` | List documents |
| `POST` | `/auth/login` | User authentication |

### Example API Calls

**Upload Document:**
```bash
curl -X POST "http://localhost:8000/upload" \
  -H "Content-Type: multipart/form-data" \
  -F "files=@document.pdf"
```

**Query Documents:**
```bash
curl -X POST "http://localhost:8000/query" \
  -H "Content-Type: application/json" \
  -d '{"query": "Show me all UAE agreements"}'
```

**Interactive Documentation:**
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

---

## 🧪 Testing

### Generate Test Data
```bash
# Create sample documents
python generate_all_docs.py
```

### Run Backend Tests
```bash
cd legal-intel-backend
python -m pytest tests/ -v
```

### Run Frontend Tests
```bash
cd legal-intel-frontend
npm test
```

### Test Coverage
```bash
# Backend coverage
pytest --cov=app tests/

# Frontend coverage  
npm test -- --coverage
```

---

## 🚀 Deployment

### Production Build

**Backend:**
```bash
# Using Gunicorn
pip install gunicorn
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker

# Using Docker
docker build -t legal-intel-backend .
docker run -p 8000:8000 legal-intel-backend
```

**Frontend:**
```bash
# Build for production
npm run build

# Serve static files
npm install -g serve
serve -s build
```

### Environment-Specific Configs

**Development:**
```env
DEBUG=True
DATABASE_URL=sqlite:///./legal_intel.db
```

**Production:**
```env
DEBUG=False
DATABASE_URL=postgresql://user:pass@host:5432/db
SECRET_KEY=production-secret-key
```

---

## 🔧 Troubleshooting

### Common Issues

**Port Conflicts:**
```bash
# Check what's using port 8000
lsof -i :8000  # macOS/Linux
netstat -ano | findstr :8000  # Windows

# Use different port
uvicorn app.main:app --port 8001
```

**Database Issues:**
```bash
# Reset database
rm legal_intel.db
# Restart application
```

**Frontend Build Errors:**
```bash
# Clear cache and reinstall
rm -rf node_modules package-lock.json
npm install
```

**API Connection Issues:**
- Verify backend is running on correct port
- Check CORS configuration
- Ensure API endpoints match frontend calls

### Debug Mode

**Backend Debug:**
```bash
# Enable debug logging
uvicorn app.main:app --reload --log-level debug
```

**Frontend Debug:**
```bash
# Enable React debug mode
REACT_APP_DEBUG=true npm start
```

---

## 🏗️ Project Structure

```
legal-intel-dashboard/
├── 📁 legal-intel-backend/
│   ├── 📁 app/
│   │   ├── 📄 main.py              # FastAPI app
│   │   ├── 📁 models/              # Database models
│   │   ├── 📁 services/            # Business logic
│   │   ├── 📁 routes/              # API endpoints
│   │   └── 📁 utils/               # Helper functions
│   ├── 📄 requirements.txt         # Python deps
│   └── 📄 Dockerfile              # Container config
├── 📁 legal-intel-frontend/
│   ├── 📁 src/
│   │   ├── 📁 components/          # React components
│   │   ├── 📁 services/            # API services
│   │   ├── 📁 types/               # TypeScript types
│   │   └── 📁 utils/               # Helper functions
│   ├── 📄 package.json             # Node.js deps
│   └── 📄 Dockerfile              # Container config
├── 📁 test_documents/              # Sample documents
├── 📄 docker-compose.yml           # Multi-container setup
├── 📄 setup.sh                     # Setup script (Unix)
├── 📄 setup.bat                    # Setup script (Windows)
└── 📄 README.md                    # This file
```

---

## 🤝 Contributing

### Development Workflow

1. **Fork & Clone**
   ```bash
   git clone https://github.com/pawelkamin-0902/legal-intel-dashboard
   cd legal-intel-dashboard
   ```

2. **Create Feature Branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

3. **Make Changes**
   - Follow code style guidelines
   - Add tests for new features
   - Update documentation

4. **Test Changes**
   ```bash
   # Run all tests
   npm test && python -m pytest
   ```

5. **Submit PR**
   ```bash
   git push origin feature/your-feature-name
   # Create pull request on GitHub
   ```

### Code Standards

- **Python**: Follow PEP 8, use type hints
- **JavaScript/TypeScript**: Use ESLint + Prettier
- **Commits**: Use conventional commit messages
- **Documentation**: Update README for API changes

---

## 📈 Scaling to Production

### Performance Optimization

**Backend Scaling:**
- Replace SQLite with PostgreSQL
- Implement Redis caching
- Add Celery for async tasks
- Use Gunicorn with multiple workers

**Frontend Optimization:**
- Code splitting and lazy loading
- CDN for static assets
- Service worker for caching
- Bundle size optimization

### AI Integration

**LLM Integration:**
```python
# Replace mock query processing
async def process_query_with_llm(query: str):
    response = await openai.ChatCompletion.create(
        model="gpt-4",
        messages=[
            {"role": "system", "content": "Legal document analyzer"},
            {"role": "user", "content": query}
        ]
    )
    return structured_response(response)
```

**Vector Search:**
- Implement semantic search with embeddings
- Use Pinecone or Weaviate for vector storage
- Add document similarity matching

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🆘 Support

- 📚 **Documentation**: Check individual component READMEs
- 🐛 **Issues**: Report bugs via GitHub Issues  
- 💬 **Discussions**: Use GitHub Discussions for questions
- 📧 **Contact**: Reach out to the development team

---

## 🗺️ Roadmap

- [ ] **Q1 2024**: Real LLM integration (OpenAI/Anthropic)
- [ ] **Q2 2024**: Advanced search with vector embeddings
- [ ] **Q3 2024**: Multi-tenant architecture
- [ ] **Q4 2024**: Mobile app development

---
