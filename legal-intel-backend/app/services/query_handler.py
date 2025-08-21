import re
from typing import Dict, List, Any
from sqlalchemy.orm import Session
from ..models.document import Document

class QueryHandler:
    def __init__(self):
        # Define query patterns and their corresponding filters
        self.query_patterns = {
            'agreement_type': {
                'nda': ['nda', 'non-disclosure', 'non disclosure', 'confidentiality'],
                'msa': ['msa', 'master service', 'master services agreement'],
                'franchise': ['franchise', 'franchisee', 'franchisor'],
                'employment': ['employment', 'employee', 'staff', 'personnel'],
                'license': ['license', 'licensing', 'licensor', 'licensee']
            },
            'jurisdiction': {
                'uae': ['uae', 'united arab emirates', 'dubai', 'abu dhabi'],
                'uk': ['uk', 'united kingdom', 'england', 'london'],
                'delaware': ['delaware', 'de'],
                'new york': ['new york', 'ny'],
                'singapore': ['singapore', 'sg']
            },
            'industry': {
                'technology': ['technology', 'tech', 'software', 'it', 'digital'],
                'healthcare': ['healthcare', 'medical', 'pharmaceutical', 'health'],
                'oil_gas': ['oil', 'gas', 'petroleum', 'energy'],
                'finance': ['finance', 'financial', 'banking', 'fintech'],
                'manufacturing': ['manufacturing', 'industrial', 'production']
            },
            'geography': {
                'middle_east': ['middle east', 'gulf', 'arab'],
                'europe': ['europe', 'european', 'eu'],
                'asia': ['asia', 'asian', 'pacific'],
                'north_america': ['north america', 'america', 'usa']
            }
        }
    
    def process_query(self, query: str, db: Session) -> Dict[str, Any]:
        """
        Process natural language query and return structured results
        """
        query_lower = query.lower()
        
        # Extract filters from query
        filters = self._extract_filters(query_lower)
        
        # Build database query
        db_query = db.query(Document)
        
        # Apply filters
        if filters.get('agreement_type'):
            db_query = db_query.filter(Document.agreement_type.ilike(f"%{filters['agreement_type']}%"))
        
        if filters.get('governing_law'):
            db_query = db_query.filter(Document.governing_law.ilike(f"%{filters['governing_law']}%"))
        
        if filters.get('industry'):
            db_query = db_query.filter(Document.industry.ilike(f"%{filters['industry']}%"))
        
        if filters.get('geography'):
            db_query = db_query.filter(Document.geography.ilike(f"%{filters['geography']}%"))
        
        # Execute query
        documents = db_query.all()
        
        # Convert to response format
        results = []
        for doc in documents:
            results.append({
                'id': doc.id,
                'filename': doc.filename,
                'agreement_type': doc.agreement_type,
                'governing_law': doc.governing_law,
                'geography': doc.geography,
                'industry': doc.industry,
                'created_at': doc.created_at.isoformat() if doc.created_at else None
            })
        
        # Determine columns based on available data
        columns = self._get_columns(results)
        
        return {
            'results': results,
            'columns': columns,
            'total_count': len(results),
            'query': query,
            'filters_applied': filters
        }
    
    def _extract_filters(self, query: str) -> Dict[str, str]:
        """
        Extract filters from natural language query
        """
        filters = {}
        
        # Check for agreement type patterns
        for agreement_type, keywords in self.query_patterns['agreement_type'].items():
            for keyword in keywords:
                if keyword in query:
                    filters['agreement_type'] = agreement_type.replace('_', ' ').title()
                    break
            if 'agreement_type' in filters:
                break
        
        # Check for jurisdiction patterns
        for jurisdiction, keywords in self.query_patterns['jurisdiction'].items():
            for keyword in keywords:
                if keyword in query:
                    filters['governing_law'] = jurisdiction.replace('_', ' ').title()
                    break
            if 'governing_law' in filters:
                break
        
        # Check for industry patterns
        for industry, keywords in self.query_patterns['industry'].items():
            for keyword in keywords:
                if keyword in query:
                    filters['industry'] = industry.replace('_', ' ').title()
                    break
            if 'industry' in filters:
                break
        
        # Check for geography patterns
        for geography, keywords in self.query_patterns['geography'].items():
            for keyword in keywords:
                if keyword in query:
                    filters['geography'] = geography.replace('_', ' ').title()
                    break
            if 'geography' in filters:
                break
        
        return filters
    
    def _get_columns(self, results: List[Dict]) -> List[str]:
        """
        Determine which columns to show based on available data
        """
        if not results:
            return ['filename', 'agreement_type', 'governing_law', 'geography', 'industry']
        
        # Check which fields have data
        has_agreement_type = any(r.get('agreement_type') for r in results)
        has_governing_law = any(r.get('governing_law') for r in results)
        has_geography = any(r.get('geography') for r in results)
        has_industry = any(r.get('industry') for r in results)
        
        columns = ['filename']
        
        if has_agreement_type:
            columns.append('agreement_type')
        if has_governing_law:
            columns.append('governing_law')
        if has_geography:
            columns.append('geography')
        if has_industry:
            columns.append('industry')
        
        return columns 