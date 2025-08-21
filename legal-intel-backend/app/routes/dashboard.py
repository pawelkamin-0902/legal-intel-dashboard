from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import Dict, Any

from ..database import get_db
from ..models.document import Document

router = APIRouter(prefix="/dashboard", tags=["dashboard"])

@router.get("/")
async def get_dashboard_data(db: Session = Depends(get_db)):
    """
    Get aggregated dashboard data and statistics
    """
    try:
        # Get total document count
        total_documents = db.query(func.count(Document.id)).scalar()
        
        # Get agreement type distribution
        agreement_types = db.query(
            Document.agreement_type,
            func.count(Document.id).label('count')
        ).filter(
            Document.agreement_type.isnot(None)
        ).group_by(
            Document.agreement_type
        ).all()
        
        agreement_type_data = {
            item.agreement_type: item.count 
            for item in agreement_types
        }
        
        # Get jurisdiction distribution
        jurisdictions = db.query(
            Document.governing_law,
            func.count(Document.id).label('count')
        ).filter(
            Document.governing_law.isnot(None)
        ).group_by(
            Document.governing_law
        ).all()
        
        jurisdiction_data = {
            item.governing_law: item.count 
            for item in jurisdictions
        }
        
        # Get industry distribution
        industries = db.query(
            Document.industry,
            func.count(Document.id).label('count')
        ).filter(
            Document.industry.isnot(None)
        ).group_by(
            Document.industry
        ).all()
        
        industry_data = {
            item.industry: item.count 
            for item in industries
        }
        
        # Get geography distribution
        geographies = db.query(
            Document.geography,
            func.count(Document.id).label('count')
        ).filter(
            Document.geography.isnot(None)
        ).group_by(
            Document.geography
        ).all()
        
        geography_data = {
            item.geography: item.count 
            for item in geographies
        }
        
        # Get recent documents
        recent_documents = db.query(Document).order_by(
            Document.created_at.desc()
        ).limit(10).all()
        
        recent_docs_data = [
            {
                'id': doc.id,
                'filename': doc.filename,
                'agreement_type': doc.agreement_type,
                'governing_law': doc.governing_law,
                'created_at': doc.created_at.isoformat() if doc.created_at else None
            }
            for doc in recent_documents
        ]
        
        return {
            'total_documents': total_documents,
            'agreement_types': agreement_type_data,
            'jurisdictions': jurisdiction_data,
            'industries': industry_data,
            'geographies': geography_data,
            'recent_documents': recent_docs_data
        }
        
    except Exception as e:
        return {
            'error': f"Failed to fetch dashboard data: {str(e)}",
            'total_documents': 0,
            'agreement_types': {},
            'jurisdictions': {},
            'industries': {},
            'geographies': {},
            'recent_documents': []
        }

@router.get("/documents")
async def get_all_documents(db: Session = Depends(get_db)):
    """
    Get all documents with metadata
    """
    try:
        documents = db.query(Document).order_by(Document.created_at.desc()).all()
        
        return [
            {
                'id': doc.id,
                'filename': doc.filename,
                'agreement_type': doc.agreement_type,
                'governing_law': doc.governing_law,
                'geography': doc.geography,
                'industry': doc.industry,
                'created_at': doc.created_at.isoformat() if doc.created_at else None
            }
            for doc in documents
        ]
        
    except Exception as e:
        return [] 