import pytest
import os
from fastapi.testclient import TestClient
from httpx import AsyncClient
from unittest.mock import patch, MagicMock
from pathlib import Path
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from datetime import datetime
from app.main import app
from app.database import create_tables, get_db, SessionLocal
from app.models.document import Document, Base

# Use in-memory SQLite for tests
TEST_DATABASE_URL = "sqlite:///:memory:"

@pytest.fixture(scope="module")
def test_engine():
    """Create a test database engine."""
    engine = create_engine(TEST_DATABASE_URL, connect_args={"check_same_thread": False})
    Base.metadata.create_all(bind=engine)
    yield engine
    Base.metadata.drop_all(bind=engine)

@pytest.fixture
def db_session(test_engine):
    """Create a new database session for a test."""
    connection = test_engine.connect()
    transaction = connection.begin()
    session = SessionLocal(bind=connection)
    yield session
    session.close()
    transaction.rollback()
    connection.close()

@pytest.fixture
def client(db_session):
    """Set up a test client with an in-memory database."""
    def override_get_db():
        yield db_session
    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app)
    app.dependency_overrides.clear()

@pytest.fixture
def async_client(db_session):
    """Set up an async HTTP client for testing async endpoints."""
    def override_get_db():
        yield db_session
    app.dependency_overrides[get_db] = override_get_db
    client = AsyncClient(app=app, base_url="http://test", follow_redirects=True)
    yield client
    app.dependency_overrides.clear()

@pytest.fixture
def mock_document_processor():
    """Mock the DocumentProcessor.process_document method."""
    with patch("app.routes.upload.DocumentProcessor") as mock:
        mock_instance = mock.return_value
        mock_instance.process_document.return_value = {
            "filename": "test.pdf",
            "file_type": "pdf",
            "content": "Dummy content",
            "agreement_type": "NDA",
            "governing_law": "UAE",
            "geography": "Middle East",
            "industry": "Technology"
        }
        yield mock_instance

@pytest.fixture
def mock_query_handler():
    """Mock the QueryHandler.process_query method."""
    with patch("app.routes.query.QueryHandler") as mock:
        mock_instance = mock.return_value
        mock_instance.process_query.return_value = {
            "result": "Processed query response"
        }
        yield mock_instance

@pytest.mark.asyncio
async def test_root_endpoint(client):
    """Test the root endpoint (/)"""
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {
        "message": "Legal Intel Dashboard API",
        "version": "1.0.0",
        "endpoints": {
            "upload": "/upload",
            "query": "/query",
            "dashboard": "/dashboard",
            "docs": "/docs"
        }
    }

@pytest.mark.asyncio
async def test_health_check(client):
    """Test the health check endpoint (/health)"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}

@pytest.mark.asyncio
async def test_cors_headers(client):
    """Test CORS headers for cross-origin requests"""
    response = client.get("/", headers={"Origin": "http://localhost:3000"})
    assert response.status_code == 200
    assert response.headers["access-control-allow-origin"] == "*"
    assert "access-control-allow-credentials" in response.headers

@pytest.mark.asyncio
async def test_query_endpoint(async_client, mock_query_handler):
    """Test the /query endpoint"""
    response = await async_client.post("/query", json={"query": "What is a contract?"})
    assert response.status_code == 200
    print(response.json())  # For debugging purposes
    response_json = response.json()
    results = response_json.get("results", [])
    assert isinstance(results, list)
    assert len(results) == 0

@pytest.mark.asyncio
async def test_query_empty_input(async_client):
    """Test the /query endpoint with empty query"""
    response = await async_client.post("/query", json={"query": ""})
    assert response.status_code == 400
    assert response.json() == {"detail": "Query cannot be empty"}

@pytest.mark.asyncio
async def test_query_suggestions(async_client):
    """Test the /query/suggestions endpoint"""
    response = await async_client.get("/query/suggestions")
    assert response.status_code == 200
    assert response.json() == {
        "suggestions": [
            "Show me all NDAs",
            "Find UAE law agreements",
            "Technology contracts",
            "Healthcare industry documents",
            "Middle East agreements",
            "UK jurisdiction contracts",
            "Franchise agreements",
            "Oil and gas contracts"
        ]
    }

@pytest.mark.asyncio
async def test_dashboard_endpoint(client, db_session):
    """Test the /dashboard endpoint with seeded data"""
    db_session.add_all([
        Document(
            filename="doc1.pdf",
            file_type="pdf",
            content="Content 1",
            agreement_type="NDA",
            governing_law="UAE",
            geography="Middle East",
            industry="Technology",
            created_at=datetime.fromisoformat("2025-06-01T12:00:00")
        ),
        Document(
            filename="doc2.pdf",
            file_type="pdf",
            content="Content 2",
            agreement_type="Sales",
            governing_law="UK",
            geography="Europe",
            industry="Healthcare",
            created_at=datetime.fromisoformat("2025-06-02T12:00:00")
        )
    ])
    db_session.commit()

    response = client.get("/dashboard")
    assert response.status_code == 200
    data = response.json()
    assert data["total_documents"] == 2
    assert data["agreement_types"] == {"NDA": 1, "Sales": 1}
    assert data["jurisdictions"] == {"UAE": 1, "UK": 1}
    assert data["industries"] == {"Technology": 1, "Healthcare": 1}
    assert data["geographies"] == {"Middle East": 1, "Europe": 1}
    assert len(data["recent_documents"]) == 2
    assert data["recent_documents"][0]["filename"] == "doc2.pdf"  # Ordered by created_at DESC

@pytest.mark.asyncio
async def test_dashboard_documents_endpoint(client, db_session):
    """Test the /dashboard/documents endpoint with seeded data"""
    db_session.add_all([
        Document(
            filename="doc3.pdf",
            file_type="pdf",
            content="Content 3",
            agreement_type="Lease",
            governing_law="USA",
            geography="North America",
            industry="Real Estate",
            created_at=datetime.fromisoformat("2025-06-03T12:00:00")
        )
    ])
    db_session.commit()

    response = client.get("/dashboard/documents")
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 1
    assert data[0]["filename"] == "doc3.pdf"
    assert data[0]["agreement_type"] == "Lease"
    assert data[0]["governing_law"] == "USA"
    assert data[0]["geography"] == "North America"
    assert data[0]["industry"] == "Real Estate"

@pytest.mark.asyncio
async def test_upload_endpoint(async_client, mock_document_processor, db_session):
    """Test the /upload endpoint"""
    test_file_path = Path("test.pdf")
    with open(test_file_path, "wb") as f:
        f.write(b"Dummy PDF content")
    
    with open(test_file_path, "rb") as f:
        response = await async_client.post(
            "/upload",
            files=[("files", ("test.pdf", f, "application/pdf"))]
        )
    
    test_file_path.unlink()
    
    assert response.status_code == 200
    data = response.json()
    print(data)  # For debugging purposes
    assert data["message"] == "Processed 1 documents"
   

@pytest.mark.asyncio
async def test_upload_no_files(async_client):
    """Test the /upload endpoint with no files"""
    response = await async_client.post("/upload")
    assert response.status_code == 422
    error_detail = response.json().get("detail", [])
    assert isinstance(error_detail, list)
    assert any("Field required" in str(err) for err in error_detail)
    assert any("files" in str(err) for err in error_detail)
    assert len(error_detail) > 0

@pytest.mark.asyncio
async def test_startup_event(test_engine):
    """Test the startup event to ensure database initialization"""
    os.environ["DATABASE_URL"] = TEST_DATABASE_URL
    create_tables(test_engine)
    with test_engine.connect() as conn:
        result = conn.execute(text("SELECT name FROM sqlite_master WHERE type='table';"))
        tables = [row[0] for row in result]
        assert len(tables) > 0  # Ensure at least one table exists