import PyPDF2
import pdfplumber
from docx import Document
import io
from typing import Dict, Any, Optional
from .metadata_extractor import MetadataExtractor

class DocumentProcessor:
    def __init__(self):
        self.metadata_extractor = MetadataExtractor()
    
    def process_document(self, file_content: bytes, filename: str) -> Dict[str, Any]:
        """
        Process a document and extract text and metadata
        """
        file_type = self._get_file_type(filename)
        text = self._extract_text(file_content, file_type)
        metadata = self.metadata_extractor.extract_metadata(text)
        
        return {
            'filename': filename,
            'file_type': file_type,
            'content': text,
            **metadata
        }
    
    def _get_file_type(self, filename: str) -> str:
        """
        Determine file type from filename extension
        """
        if filename.lower().endswith('.pdf'):
            return 'pdf'
        elif filename.lower().endswith('.docx'):
            return 'docx'
        elif filename.lower().endswith('.doc'):
            return 'doc'
        else:
            return 'unknown'
    
    def _extract_text(self, file_content: bytes, file_type: str) -> str:
        """
        Extract text from document based on file type
        """
        if file_type == 'pdf':
            return self._extract_text_from_pdf(file_content)
        elif file_type == 'docx':
            return self._extract_text_from_docx(file_content)
        else:
            raise ValueError(f"Unsupported file type: {file_type}")
    
    def _extract_text_from_pdf(self, file_content: bytes) -> str:
        """
        Extract text from PDF using pdfplumber (more reliable than PyPDF2)
        """
        try:
            with pdfplumber.open(io.BytesIO(file_content)) as pdf:
                text = ""
                for page in pdf.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n"
                return text.strip()
        except Exception as e:
            # Fallback to PyPDF2 if pdfplumber fails
            try:
                pdf_reader = PyPDF2.PdfReader(io.BytesIO(file_content))
                text = ""
                for page in pdf_reader.pages:
                    text += page.extract_text() + "\n"
                return text.strip()
            except Exception as e2:
                raise Exception(f"Failed to extract text from PDF: {str(e2)}")
    
    def _extract_text_from_docx(self, file_content: bytes) -> str:
        """
        Extract text from DOCX file
        """
        try:
            doc = Document(io.BytesIO(file_content))
            text = ""
            for paragraph in doc.paragraphs:
                text += paragraph.text + "\n"
            return text.strip()
        except Exception as e:
            raise Exception(f"Failed to extract text from DOCX: {str(e)}") 