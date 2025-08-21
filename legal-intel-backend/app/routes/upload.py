from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
import io

from ..database import get_db
from ..models.document import Document
from ..services.document_processor import DocumentProcessor

router = APIRouter(prefix="/upload", tags=["upload"])
document_processor = DocumentProcessor()

@router.post("/")
async def upload_documents(
    files: List[UploadFile] = File(...),
    db: Session = Depends(get_db)
):
    """
    Upload multiple documents and extract metadata
    """
    if not files:
        raise HTTPException(status_code=400, detail="No files provided")
    
    results = []
    
    for file in files:
        try:
            # Validate file type
            if not file.filename.lower().endswith(('.pdf', '.docx', '.doc')):
                raise HTTPException(
                    status_code=400, 
                    detail=f"Unsupported file type: {file.filename}"
                )
            
            # Read file content
            content = await file.read()
            
            # Process document
            processed_data = document_processor.process_document(content, file.filename)
            
            # Create database record
            db_document = Document(
                filename=processed_data['filename'],
                file_type=processed_data['file_type'],
                content=processed_data['content'],
                agreement_type=processed_data.get('agreement_type'),
                governing_law=processed_data.get('governing_law'),
                geography=processed_data.get('geography'),
                industry=processed_data.get('industry')
            )
            
            db.add(db_document)
            db.commit()
            db.refresh(db_document)
            
            results.append({
                'filename': file.filename,
                'status': 'success',
                'id': db_document.id,
                'metadata': {
                    'agreement_type': processed_data.get('agreement_type'),
                    'governing_law': processed_data.get('governing_law'),
                    'geography': processed_data.get('geography'),
                    'industry': processed_data.get('industry')
                }
            })
            
        except Exception as e:
            results.append({
                'filename': file.filename,
                'status': 'error',
                'error': str(e)
            })
    
    return {
        'message': f'Processed {len(files)} documents',
        'results': results,
        'successful': len([r for r in results if r['status'] == 'success']),
        'failed': len([r for r in results if r['status'] == 'error'])
    } 