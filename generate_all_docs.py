#!/usr/bin/env python3
import os
from docx import Document
from docx.shared import Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

def create_docx(filename, title, content):
    """Create a .docx document with the given title and content."""
    doc = Document()
    
    # Add title
    title_para = doc.add_paragraph()
    title_run = title_para.add_run(title)
    title_run.bold = True
    title_run.font.size = Inches(0.5)
    title_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    # Add spacing
    doc.add_paragraph()
    
    # Add content
    paragraphs = content.split('\n\n')
    for para in paragraphs:
        if para.strip():
            doc.add_paragraph(para.strip())
    
    # Save the document
    doc.save(filename)
    print(f"Created: {filename}")

def create_pdf(filename, title, content):
    doc = SimpleDocTemplate(filename, pagesize=letter)
    styles = getSampleStyleSheet()
    story = []
    
    # Title style
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=16,
        spaceAfter=30,
        alignment=1
    )
    
    story.append(Paragraph(title, title_style))
    story.append(Spacer(1, 12))
    
    for para in content.split('\n\n'):
        if para.strip():
            story.append(Paragraph(para.strip(), styles['Normal']))
            story.append(Spacer(1, 6))
    
    doc.build(story)
    print(f"Created: {filename}")

# Create directories
os.makedirs('test_documents/batch_1', exist_ok=True)
os.makedirs('test_documents/batch_2', exist_ok=True)

# Document templates
documents = {
    'nda_techcorp_dubai': {
        'title': 'NON-DISCLOSURE AGREEMENT',
        'content': '''This Non-Disclosure Agreement is entered into on January 15, 2024, between TechCorp Solutions LLC, a company incorporated under the laws of the United Arab Emirates with its principal place of business in Dubai, UAE, and InnovateTech FZ-LLC, a company incorporated under the laws of the UAE with its principal place of business in Dubai Internet City, UAE.

WHEREAS, the parties wish to explore potential business opportunities in the technology sector, specifically relating to artificial intelligence and machine learning solutions for the Middle East market;

NOW, THEREFORE, in consideration of the mutual covenants contained herein, the parties agree as follows:

1. CONFIDENTIAL INFORMATION
The Disclosing Party may disclose proprietary information including but not limited to software algorithms, client databases, financial projections, and strategic plans related to technology development in the UAE and broader Middle East region.

2. OBLIGATIONS
The Receiving Party agrees to maintain strict confidentiality of all disclosed information and use the information solely for evaluation purposes.

3. GOVERNING LAW
This Agreement shall be governed by and construed in accordance with the laws of the United Arab Emirates.

IN WITNESS WHEREOF, the parties have executed this Agreement.

TECHCORP SOLUTIONS LLC          INNOVATETECH FZ-LLC
By: Ahmed Al-Rashid              By: Sarah Johnson
Title: Managing Director         Title: CEO'''
    },
    
    'msa_healthcare_london': {
        'title': 'MASTER SERVICE AGREEMENT',
        'content': '''This Master Service Agreement is entered into on March 22, 2024, between MedTech Innovations Ltd., a company incorporated under the laws of England and Wales with its registered office in London, United Kingdom, and NHS Digital Solutions, a body corporate established under UK law with its principal office in London, UK.

WHEREAS, Provider specializes in healthcare technology solutions and digital transformation services for the European healthcare market;

NOW, THEREFORE, the parties agree as follows:

1. SERVICES
Provider shall provide healthcare technology consulting, software development, and digital transformation services.

2. SCOPE OF WORK
Services may include electronic health record system development, healthcare data analytics platforms, and telemedicine solution implementation.

3. INDUSTRY FOCUS
All services shall be tailored specifically for the healthcare industry, including hospitals, clinics, and pharmaceutical companies.

4. GOVERNING LAW
This Agreement shall be governed by the laws of England and Wales.

IN WITNESS WHEREOF, the parties have executed this Agreement.

MEDTECH INNOVATIONS LTD.        NHS DIGITAL SOLUTIONS
By: Dr. James Mitchell           By: Emma Thompson
Title: Chief Executive Officer   Title: Director of Technology'''
    },
    
    'franchise_agreement_oilgas_abudhabi': {
        'title': 'FRANCHISE AGREEMENT',
        'content': '''This Franchise Agreement is made on February 10, 2024, between Petroleum Services International LLC, a limited liability company organized under the laws of the United Arab Emirates with its principal place of business in Abu Dhabi, UAE, and Gulf Energy Partners LLC, a company incorporated under UAE law with its office in Abu Dhabi, UAE.

BACKGROUND
Franchisor has developed a successful business model for providing oil and gas equipment services and maintenance solutions throughout the Middle East region.

AGREEMENT
NOW, THEREFORE, in consideration of the mutual covenants herein, the parties agree:

1. GRANT OF FRANCHISE
Franchisor hereby grants to Franchisee the right to operate an oil and gas services business under the "PetroServe" brand name within the territory of Abu Dhabi Emirate, UAE.

2. INDUSTRY SPECIALIZATION
The franchise business shall focus exclusively on oil field equipment maintenance, gas processing facility services, and petroleum industry consulting.

3. GOVERNING LAW
This Agreement shall be governed by the laws of the United Arab Emirates.

IN WITNESS WHEREOF, the parties execute this Agreement.

PETROLEUM SERVICES INTERNATIONAL LLC    GULF ENERGY PARTNERS LLC
By: Khalid Al-Mansouri                 By: Rashid Al-Zaabi
Title: Managing Director                Title: General Manager'''
    },
    
    'supply_agreement_manufacturing_delaware': {
        'title': 'SUPPLY AGREEMENT',
        'content': '''This Supply Agreement is entered into on April 5, 2024, between Industrial Components Corp., a Delaware corporation with its principal place of business in Wilmington, Delaware, and Manufacturing Solutions Inc., a Delaware corporation with its headquarters in Dover, Delaware.

WHEREAS, Supplier manufactures and supplies industrial components for the manufacturing sector;

AGREEMENT
The parties hereby agree as follows:

1. PRODUCTS
Supplier agrees to manufacture and supply industrial components including precision machined parts, assembly line components, and manufacturing automation systems.

2. INDUSTRY APPLICATION
All products shall be designed and manufactured specifically for the manufacturing industry, including automotive, aerospace, and industrial equipment sectors.

3. GOVERNING LAW
This Agreement shall be governed by the laws of the State of Delaware.

IN WITNESS WHEREOF, the parties have executed this Agreement.

INDUSTRIAL COMPONENTS CORP.     MANUFACTURING SOLUTIONS INC.
By: Robert Henderson            By: Maria Rodriguez
Title: President                Title: Chief Procurement Officer'''
    },
    
    'consulting_agreement_fintech_singapore': {
        'title': 'CONSULTING AGREEMENT',
        'content': '''This Consulting Agreement is made on May 18, 2024, between FinTech Advisors Pte Ltd, a company incorporated in Singapore with its registered office in Singapore, and Digital Banking Solutions Pte Ltd, a Singapore incorporated company with its principal place of business in Singapore.

WHEREAS, Consultant has expertise in financial technology and digital banking solutions for the Asia-Pacific region;

NOW, THEREFORE, the parties agree:

1. CONSULTING SERVICES
Consultant shall provide fintech product strategy development, regulatory compliance consulting for Singapore and Asia-Pacific markets, and digital payment system advisory.

2. INDUSTRY FOCUS
All consulting services shall be tailored specifically for the financial technology industry, including digital banking, payment processing, and financial services innovation.

3. GOVERNING LAW
This Agreement shall be governed by the laws of Singapore.

IN WITNESS WHEREOF, the parties execute this Agreement.

FINTECH ADVISORS PTE LTD        DIGITAL BANKING SOLUTIONS PTE LTD
By: Lim Wei Ming                By: Jennifer Tan
Title: Managing Director         Title: Chief Executive Officer'''
    },
    
    'nda_biotech_newyork': {
        'title': 'MUTUAL NON-DISCLOSURE AGREEMENT',
        'content': '''This Mutual Non-Disclosure Agreement is entered into on June 8, 2024, between BioInnovate Labs Inc., a New York corporation with its principal place of business in New York, New York, and Pharma Research Corp., a Delaware corporation with offices in New York, New York.

WHEREAS, the parties wish to explore potential collaboration opportunities in biotechnology and pharmaceutical research;

AGREEMENT
NOW, THEREFORE, the parties agree as follows:

1. CONFIDENTIAL INFORMATION
Each party may disclose confidential information including biotechnology research data, pharmaceutical formulations, and clinical trial results.

2. INDUSTRY SPECIALIZATION
All discussions and potential collaborations shall focus on the healthcare and biotechnology industries, specifically pharmaceutical research and development.

3. GOVERNING LAW
This Agreement shall be governed by the laws of the State of New York.

IN WITNESS WHEREOF, the parties have executed this Agreement.

BIOINNOVATE LABS INC.           PHARMA RESEARCH CORP.
By: Dr. Sarah Chen              By: Dr. Michael Thompson
Title: Chief Scientific Officer  Title: Vice President, Research'''
    },
    
    'msa_energy_uae': {
        'title': 'MASTER SERVICE AGREEMENT',
        'content': '''This Master Service Agreement is entered into on July 12, 2024, between Renewable Energy Solutions LLC, a company incorporated under the laws of the United Arab Emirates with its principal place of business in Dubai, UAE, and Emirates Clean Energy Corp., a UAE company with its headquarters in Abu Dhabi, UAE.

BACKGROUND
Service Provider specializes in renewable energy consulting and implementation services throughout the Middle East region.

TERMS AND CONDITIONS

1. SERVICES OVERVIEW
Service Provider shall provide renewable energy consulting, project management, and technical advisory services.

2. INDUSTRY FOCUS
All services shall be specifically tailored for the energy sector, with emphasis on renewable energy development and oil and gas industry energy transition.

3. GEOGRAPHIC COVERAGE
Services shall be provided primarily within the United Arab Emirates and broader Middle East region.

4. GOVERNING LAW
This Agreement shall be governed by and construed in accordance with the laws of the United Arab Emirates.

IN WITNESS WHEREOF, the parties have executed this Agreement.

RENEWABLE ENERGY SOLUTIONS LLC   EMIRATES CLEAN ENERGY CORP.
By: Omar Al-Mahmoud             By: Fatima Al-Zahra
Title: Managing Director         Title: Chief Executive Officer'''
    },
    
    'partnership_agreement_tech_california': {
        'title': 'STRATEGIC PARTNERSHIP AGREEMENT',
        'content': '''This Strategic Partnership Agreement is entered into on August 20, 2024, between Silicon Valley Innovations Inc., a California corporation with its principal place of business in San Francisco, California, and Tech Venture Partners LLC, a Delaware limited liability company with offices in Palo Alto, California.

WHEREAS, Partner A develops cutting-edge technology solutions for the software industry;
WHEREAS, Partner B provides venture capital and strategic advisory services to technology companies;

AGREEMENT
NOW, THEREFORE, the parties agree as follows:

1. PARTNERSHIP OBJECTIVES
The partnership shall focus on technology startup incubation and acceleration, software development and commercialization, and market expansion in North America and Asia-Pacific regions.

2. INDUSTRY FOCUS
The partnership shall concentrate on the technology industry, specifically Software as a Service platforms, artificial intelligence and machine learning, and enterprise software development.

3. GOVERNING LAW
This Agreement shall be governed by the laws of the State of California.

IN WITNESS WHEREOF, the parties execute this Agreement.

SILICON VALLEY INNOVATIONS INC.  TECH VENTURE PARTNERS LLC
By: David Kim                    By: Jennifer Martinez
Title: Chief Executive Officer    Title: Managing Partner'''
    },
    
    'licensing_agreement_pharma_uk': {
        'title': 'LICENSING AGREEMENT',
        'content': '''This Licensing Agreement is made on September 14, 2024, between Pharmaceutical Research Ltd., a company incorporated under the laws of England and Wales with its registered office in Cambridge, United Kingdom, and Global Pharma Distribution plc, a public limited company incorporated under UK law with its headquarters in London, United Kingdom.

BACKGROUND
Licensor has developed proprietary pharmaceutical compounds and wishes to license certain rights to Licensee for commercialization in specified territories.

AGREEMENT TERMS

1. LICENSED PRODUCTS
Licensor hereby grants to Licensee an exclusive license to manufacture, market, and distribute pharmaceutical products including cardiovascular medication compounds and diabetes treatment formulations.

2. INDUSTRY APPLICATION
All licensed products are specifically designed for the pharmaceutical and healthcare industries, including hospital and clinical use and retail pharmacy distribution.

3. GOVERNING LAW
This Agreement shall be governed by the laws of England and Wales.

IN WITNESS WHEREOF, the parties have executed this Agreement.

PHARMACEUTICAL RESEARCH LTD.     GLOBAL PHARMA DISTRIBUTION PLC
By: Dr. Elizabeth Moore          By: James Wilson
Title: Chief Executive Officer   Title: Managing Director'''
    },
    
    'service_agreement_logistics_texas': {
        'title': 'SERVICE AGREEMENT',
        'content': '''This Service Agreement is entered into on October 25, 2024, between Lone Star Logistics Inc., a Texas corporation with its principal place of business in Houston, Texas, and Industrial Supply Chain Corp., a Delaware corporation with operations in Dallas, Texas.

WHEREAS, Service Provider specializes in logistics and supply chain management services;

AGREEMENT

1. SERVICES
Service Provider shall provide logistics services including warehousing and distribution management, transportation coordination, and supply chain optimization.

2. INDUSTRY SPECIALIZATION
Services shall be tailored specifically for the manufacturing and industrial sectors, including automotive parts distribution and industrial equipment logistics.

3. GEOGRAPHIC COVERAGE
Services shall be provided primarily within Texas and the broader Southwest United States.

4. GOVERNING LAW
This Agreement shall be governed by the laws of the State of Texas.

IN WITNESS WHEREOF, the parties have executed this Agreement.

LONE STAR LOGISTICS INC.        INDUSTRIAL SUPPLY CHAIN CORP.
By: Thomas Rodriguez            By: Patricia Johnson
Title: President                Title: Chief Operations Officer'''
    }
}

# Define batch assignments
batch1_docs = [
    'nda_techcorp_dubai',
    'msa_healthcare_london', 
    'franchise_agreement_oilgas_abudhabi',
    'supply_agreement_manufacturing_delaware',
    'consulting_agreement_fintech_singapore'
]

batch2_docs = [
    'nda_biotech_newyork',
    'msa_energy_uae',
    'partnership_agreement_tech_california',
    'licensing_agreement_pharma_uk',
    'service_agreement_logistics_texas'
]

print("Generating test documents...")
print("=" * 50)

# Generate Batch 1 documents
print("\nGenerating Batch 1 documents:")
for doc_name in batch1_docs:
    doc_info = documents[doc_name]
    
    # Create .docx version
    docx_filename = f'test_documents/batch_1/{doc_name}.docx'
    create_docx(docx_filename, doc_info['title'], doc_info['content'])
    
    # Create .pdf version
    pdf_filename = f'test_documents/batch_1/{doc_name}.pdf'
    create_pdf(pdf_filename, doc_info['title'], doc_info['content'])

# Generate Batch 2 documents
print("\nGenerating Batch 2 documents:")
for doc_name in batch2_docs:
    doc_info = documents[doc_name]
    
    # Create .docx version
    docx_filename = f'test_documents/batch_2/{doc_name}.docx'
    create_docx(docx_filename, doc_info['title'], doc_info['content'])
    
    # Create .pdf version
    pdf_filename = f'test_documents/batch_2/{doc_name}.pdf'
    create_pdf(pdf_filename, doc_info['title'], doc_info['content'])

print("\n" + "=" * 50)
print("Document generation complete!")
print(f"Created {len(batch1_docs) + len(batch2_docs)} documents in each format")
print(f"Total files created: {(len(batch1_docs) + len(batch2_docs)) * 2}")
print(f"\nDirectory structure:")
print(f"test_documents/")
print(f"├── batch_1/")
for doc in batch1_docs:
    print(f"│   ├── {doc}.docx")
    print(f"│   └── {doc}.pdf")
print(f"└── batch_2/")
for doc in batch2_docs:
    print(f"    ├── {doc}.docx")
    print(f"    └── {doc}.pdf")

if __name__ == "__main__":
    main() 