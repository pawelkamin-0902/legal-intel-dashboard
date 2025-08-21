from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Optional

from ..database import get_db
from ..services.query_handler import QueryHandler

router = APIRouter(prefix="/query", tags=["query"])
query_handler = QueryHandler()

class QueryRequest(BaseModel):
    query: str

@router.post("/")
async def process_query(
    request: QueryRequest,
    db: Session = Depends(get_db)
):
    """
    Process natural language query and return structured results
    """
    if not request.query.strip():
        raise HTTPException(status_code=400, detail="Query cannot be empty")
    
    try:
        result = query_handler.process_query(request.query, db)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Query processing failed: {str(e)}")

@router.get("/suggestions")
async def get_query_suggestions():
    """
    Get suggested queries for users
    """
    suggestions = [
        "Show me all NDAs",
        "Find UAE law agreements",
        "Technology contracts",
        "Healthcare industry documents",
        "Middle East agreements",
        "UK jurisdiction contracts",
        "Franchise agreements",
        "Oil and gas contracts"
    ]
    
    return {
        'suggestions': suggestions
    } 