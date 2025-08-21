#!/usr/bin/env python3
"""
Script to generate synthetic legal documents for testing the Legal Intel platform.
Generates both .docx and .pdf versions of the documents described in synthetic_legal_docs.md
"""

import os
from docx import Document
from docx.shared import Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
import io

# Document content from synthetic_legal_docs.md
DOCUMENTS = {
    # Batch 1
    "nda_techcorp_dubai": {
        "title": "NON-DISCLOSURE AGREEMENT",
        "content": """This Non-Disclosure Agreement ("Agreement") is entered into on January 15, 2024, between TechCorp Solutions LLC, a company incorporated under the laws of the United Arab Emirates with its principal place of business in Dubai, UAE ("Disclosing Party"), and InnovateTech FZ-LLC, a company incorporated under the laws of the UAE with its principal place of business in Dubai Internet City, UAE ("Receiving Party").

WHEREAS, the parties wish to explore potential business opportunities in the technology sector, specifically relating to artificial intelligence and machine learning solutions for the Middle East market;

NOW, THEREFORE, in consideration of the mutual covenants contained herein, the parties agree as follows:

1. CONFIDENTIAL INFORMATION
The Disclosing Party may disclose proprietary information including but not limited to software algorithms, client databases, financial projections, and strategic plans related to technology development in the UAE and broader Middle East region.

2. OBLIGATIONS
The Receiving Party agrees to:
- Maintain strict confidentiality of all disclosed information
- Use the information solely for evaluation purposes
- Not disclose information to third parties without written consent

3. GOVERNING LAW
This Agreement shall be governed by and construed in accordance with the laws of the United Arab Emirates. Any disputes arising hereunder shall be subject to the exclusive jurisdiction of the courts of Dubai, UAE.

4. TERM
This Agreement shall remain in effect for a period of three (3) years from the date first written above.

IN WITNESS WHEREOF, the parties have executed this Agreement as of the date first written above.

TECHCORP SOLUTIONS LLC          INNOVATETECH FZ-LLC
By: Ahmed Al-Rashid              By: Sarah Johnson
Title: Managing Director         Title: CEO"""
    },
    
    "msa_healthcare_london": {
        "title": "MASTER SERVICE AGREEMENT",
        "content": """This Master Service Agreement ("MSA") is entered into on March 22, 2024, between MedTech Innovations Ltd., a company incorporated under the laws of England and Wales with its registered office in London, United Kingdom ("Provider"), and NHS Digital Solutions, a body corporate established under UK law with its principal office in London, UK ("Client").

RECITALS
WHEREAS, Provider specializes in healthcare technology solutions and digital transformation services for the European healthcare market;
WHEREAS, Client requires ongoing technology consulting and implementation services;

NOW, THEREFORE, the parties agree as follows:

1. SERVICES
Provider shall provide healthcare technology consulting, software development, and digital transformation services as specified in individual Statements of Work ("SOWs") to be executed under this MSA.

2. SCOPE OF WORK
Services may include but are not limited to:
- Electronic health record system development
- Healthcare data analytics platforms
- Telemedicine solution implementation
- Compliance consulting for UK healthcare regulations

3. GEOGRAPHIC COVERAGE
Services shall be provided primarily within the United Kingdom and Europe, with potential expansion to other territories as mutually agreed.

4. INDUSTRY FOCUS
All services shall be tailored specifically for the healthcare industry, including hospitals, clinics, pharmaceutical companies, and healthcare technology providers.

5. GOVERNING LAW
This Agreement shall be governed by the laws of England and Wales. The parties submit to the exclusive jurisdiction of the courts of England and Wales.

6. TERM
This MSA shall commence on the date first written above and shall continue for an initial term of two (2) years, renewable by mutual written agreement.

IN WITNESS WHEREOF, the parties have executed this Agreement.

MEDTECH INNOVATIONS LTD.        NHS DIGITAL SOLUTIONS
By: Dr. James Mitchell           By: Emma Thompson
Title: Chief Executive Officer   Title: Director of Technology
Date: March 22, 2024            Date: March 22, 2024"""
    },
    
    "franchise_agreement_oilgas_abudhabi": {
        "title": "FRANCHISE AGREEMENT",
        "content": """This Franchise Agreement ("Agreement") is made on February 10, 2024, between Petroleum Services International LLC, a limited liability company organized under the laws of the United Arab Emirates with its principal place of business in Abu Dhabi, UAE ("Franchisor"), and Gulf Energy Partners LLC, a company incorporated under UAE law with its office in Abu Dhabi, UAE ("Franchisee").

BACKGROUND
Franchisor has developed a successful business model for providing oil and gas equipment services and maintenance solutions throughout the Middle East region. Franchisor desires to expand its operations through franchising.

AGREEMENT
NOW, THEREFORE, in consideration of the mutual covenants herein, the parties agree:

1. GRANT OF FRANCHISE
Franchisor hereby grants to Franchisee the right to operate an oil and gas services business under the "PetroServe" brand name and system within the territory of Abu Dhabi Emirate, UAE.

2. TERRITORY
The exclusive territory shall include Abu Dhabi Emirate and surrounding areas within the UAE, focusing on oil and gas facilities in the region.

3. INDUSTRY SPECIALIZATION
The franchise business shall focus exclusively on:
- Oil field equipment maintenance
- Gas processing facility services
- Petroleum industry consulting
- Energy sector technical support

4. SERVICES
Franchisee shall provide standardized services including equipment maintenance, technical consulting, and emergency response services to oil and gas companies operating in the Middle East.

5. ROYALTIES
Franchisee shall pay to Franchisor a royalty fee equal to 8% of gross revenues from franchise operations.

6. GOVERNING LAW
This Agreement shall be governed by the laws of the United Arab Emirates. Any disputes shall be resolved through arbitration in Abu Dhabi, UAE.

7. TERM
This Agreement shall have an initial term of ten (10) years, commencing on the date first written above.

IN WITNESS WHEREOF, the parties execute this Agreement.

PETROLEUM SERVICES INTERNATIONAL LLC    GULF ENERGY PARTNERS LLC
By: Khalid Al-Mansouri                 By: Rashid Al-Zaabi
Title: Managing Director                Title: General Manager"""
    },
    
    "supply_agreement_manufacturing_delaware": {
        "title": "SUPPLY AGREEMENT",
        "content": """This Supply Agreement ("Agreement") is entered into on April 5, 2024, between Industrial Components Corp., a Delaware corporation with its principal place of business in Wilmington, Delaware ("Supplier"), and Manufacturing Solutions Inc., a Delaware corporation with its headquarters in Dover, Delaware ("Buyer").

RECITALS
WHEREAS, Supplier manufactures and supplies industrial components for the manufacturing sector;
WHEREAS, Buyer requires a reliable supply of manufacturing components for its operations;

AGREEMENT
The parties hereby agree as follows:

1. PRODUCTS
Supplier agrees to manufacture and supply industrial components including but not limited to:
- Precision machined parts
- Assembly line components
- Quality control equipment
- Manufacturing automation systems

2. INDUSTRY APPLICATION
All products shall be designed and manufactured specifically for the manufacturing industry, including automotive, aerospace, and industrial equipment sectors.

3. GEOGRAPHIC SCOPE
Initial supply operations shall focus on the Delaware region and broader Mid-Atlantic United States, with potential expansion to other North American markets.

4. QUALITY STANDARDS
All products must meet or exceed industry standards for manufacturing applications and comply with relevant safety regulations.

5. DELIVERY TERMS
Supplier shall deliver products to Buyer's manufacturing facilities in Delaware within agreed timeframes as specified in individual purchase orders.

6. PRICING
Pricing shall be as set forth in Exhibit A, attached hereto and incorporated by reference.

7. GOVERNING LAW
This Agreement shall be governed by the laws of the State of Delaware. Any legal proceedings shall be brought in the courts of Delaware.

8. TERM
This Agreement shall commence on the date first written above and continue for a period of three (3) years.

IN WITNESS WHEREOF, the parties have executed this Agreement.

INDUSTRIAL COMPONENTS CORP.     MANUFACTURING SOLUTIONS INC.
By: Robert Henderson            By: Maria Rodriguez
Title: President                Title: Chief Procurement Officer"""
    },
    
    "consulting_agreement_fintech_singapore": {
        "title": "CONSULTING AGREEMENT",
        "content": """This Consulting Agreement ("Agreement") is made on May 18, 2024, between FinTech Advisors Pte Ltd, a company incorporated in Singapore with its registered office in Singapore ("Consultant"), and Digital Banking Solutions Pte Ltd, a Singapore incorporated company with its principal place of business in Singapore ("Client").

WHEREAS, Consultant has expertise in financial technology and digital banking solutions for the Asia-Pacific region;
WHEREAS, Client seeks consulting services for fintech product development and regulatory compliance;

NOW, THEREFORE, the parties agree:

1. CONSULTING SERVICES
Consultant shall provide the following services:
- Fintech product strategy development
- Regulatory compliance consulting for Singapore and Asia-Pacific markets
- Digital payment system advisory
- Blockchain and cryptocurrency consulting

2. INDUSTRY FOCUS
All consulting services shall be tailored specifically for the financial technology industry, including digital banking, payment processing, and financial services innovation.

3. GEOGRAPHIC COVERAGE
Services shall primarily focus on Singapore and the broader Asia-Pacific region, including potential expansion to other Southeast Asian markets.

4. DELIVERABLES
Consultant shall provide strategic reports, compliance assessments, and implementation roadmaps for fintech solutions in the region.

5. COMPENSATION
Client shall pay Consultant a monthly retainer fee of SGD 15,000 plus expenses for services rendered.

6. CONFIDENTIALITY
Both parties acknowledge that confidential information may be shared and agree to maintain strict confidentiality.

7. GOVERNING LAW
This Agreement shall be governed by the laws of Singapore. Any disputes shall be subject to the jurisdiction of Singapore courts.

8. TERM
This Agreement shall commence on the date first written above and continue for twelve (12) months.

IN WITNESS WHEREOF, the parties execute this Agreement.

FINTECH ADVISORS PTE LTD        DIGITAL BANKING SOLUTIONS PTE LTD
By: Lim Wei Ming                By: Jennifer Tan
Title: Managing Director         Title: Chief Executive Officer"""
    },
    
    # Batch 2
    "nda_biotech_newyork": {
        "title": "MUTUAL NON-DISCLOSURE AGREEMENT",
        "content": """This Mutual Non-Disclosure Agreement ("Agreement") is entered into on June 8, 2024, between BioInnovate Labs Inc., a New York corporation with its principal place of business in New York, New York ("First Party"), and Pharma Research Corp., a Delaware corporation with offices in New York, New York ("Second Party").

RECITALS
WHEREAS, the parties wish to explore potential collaboration opportunities in biotechnology and pharmaceutical research;
WHEREAS, such discussions may involve the disclosure of confidential and proprietary information;

AGREEMENT
NOW, THEREFORE, the parties agree as follows:

1. CONFIDENTIAL INFORMATION
Each party may disclose confidential information including:
- Biotechnology research data
- Pharmaceutical formulations
- Clinical trial results
- Regulatory submission materials
- Healthcare industry market analysis

2. PURPOSE
The confidential information shall be used solely for evaluating potential collaboration in biotechnology and pharmaceutical development projects.

3. INDUSTRY SPECIALIZATION
All discussions and potential collaborations shall focus on the healthcare and biotechnology industries, specifically pharmaceutical research and development.

4. GEOGRAPHIC SCOPE
Initial collaboration discussions shall focus on opportunities in North America, with potential expansion to European and Asian markets.

5. OBLIGATIONS
Each party agrees to:
- Maintain confidentiality of all disclosed information
- Use information solely for evaluation purposes
- Return or destroy information upon request

6. GOVERNING LAW
This Agreement shall be governed by the laws of the State of New York. Any disputes shall be resolved in the courts of New York.

7. TERM
This Agreement shall remain in effect for two (2) years from the date first written above.

IN WITNESS WHEREOF, the parties have executed this Agreement.

BIOINNOVATE LABS INC.           PHARMA RESEARCH CORP.
By: Dr. Sarah Chen              By: Dr. Michael Thompson
Title: Chief Scientific Officer  Title: Vice President, Research"""
    },
    
    "msa_energy_uae": {
        "title": "MASTER SERVICE AGREEMENT",
        "content": """This Master Service Agreement ("MSA") is entered into on July 12, 2024, between Renewable Energy Solutions LLC, a company incorporated under the laws of the United Arab Emirates with its principal place of business in Dubai, UAE ("Service Provider"), and Emirates Clean Energy Corp., a UAE company with its headquarters in Abu Dhabi, UAE ("Client").

BACKGROUND
Service Provider specializes in renewable energy consulting and implementation services throughout the Middle East region. Client requires ongoing energy consulting and project management services.

TERMS AND CONDITIONS

1. SERVICES OVERVIEW
Service Provider shall provide renewable energy consulting, project management, and technical advisory services as detailed in individual Statements of Work.

2. SCOPE OF SERVICES
Services may include:
- Solar energy system design and implementation
- Wind energy feasibility studies
- Energy efficiency consulting
- Grid integration planning for renewable energy projects

3. INDUSTRY FOCUS
All services shall be specifically tailored for the energy sector, with emphasis on:
- Renewable energy development
- Oil and gas industry energy transition
- Utility-scale energy projects
- Industrial energy solutions

4. GEOGRAPHIC COVERAGE
Services shall be provided primarily within the United Arab Emirates and broader Middle East region, including potential projects in neighboring GCC countries.

5. PERFORMANCE STANDARDS
All services shall meet or exceed industry standards for energy consulting and comply with UAE energy regulations and environmental requirements.

6. PAYMENT TERMS
Client shall pay Service Provider according to the rates and terms specified in individual SOWs executed under this MSA.

7. GOVERNING LAW
This Agreement shall be governed by and construed in accordance with the laws of the United Arab Emirates. Disputes shall be resolved through arbitration in Dubai, UAE.

8. TERM
This MSA shall commence on the date first written above and continue for an initial term of three (3) years.

IN WITNESS WHEREOF, the parties have executed this Agreement.

RENEWABLE ENERGY SOLUTIONS LLC   EMIRATES CLEAN ENERGY CORP.
By: Omar Al-Mahmoud             By: Fatima Al-Zahra
Title: Managing Director         Title: Chief Executive Officer"""
    },
    
    "partnership_agreement_tech_california": {
        "title": "STRATEGIC PARTNERSHIP AGREEMENT",
        "content": """This Strategic Partnership Agreement ("Agreement") is entered into on August 20, 2024, between Silicon Valley Innovations Inc., a California corporation with its principal place of business in San Francisco, California ("Partner A"), and Tech Venture Partners LLC, a Delaware limited liability company with offices in Palo Alto, California ("Partner B").

RECITALS
WHEREAS, Partner A develops cutting-edge technology solutions for the software industry;
WHEREAS, Partner B provides venture capital and strategic advisory services to technology companies;
WHEREAS, the parties desire to establish a strategic partnership to accelerate technology innovation;

AGREEMENT
NOW, THEREFORE, the parties agree as follows:

1. PARTNERSHIP OBJECTIVES
The partnership shall focus on:
- Technology startup incubation and acceleration
- Software development and commercialization
- Market expansion in North America and Asia-Pacific regions
- Joint investment in emerging technology sectors

2. INDUSTRY FOCUS
The partnership shall concentrate on the technology industry, specifically:
- Software as a Service (SaaS) platforms
- Artificial intelligence and machine learning
- Fintech and digital payment solutions
- Enterprise software development

3. GEOGRAPHIC SCOPE
Initial partnership activities shall focus on California and the broader United States market, with planned expansion to international markets including Europe and Asia.

4. CONTRIBUTIONS
Partner A shall contribute technology expertise, development resources, and innovation capabilities.
Partner B shall contribute funding, strategic guidance, and market access.

5. REVENUE SHARING
Net revenues from joint ventures shall be shared equally between the partners after deduction of agreed expenses.

6. INTELLECTUAL PROPERTY
Each party retains ownership of its pre-existing intellectual property. Joint developments shall be owned equally.

7. GOVERNING LAW
This Agreement shall be governed by the laws of the State of California. Any disputes shall be resolved through binding arbitration in San Francisco, California.

8. TERM
This Agreement shall commence on the date first written above and continue for five (5) years.

IN WITNESS WHEREOF, the parties execute this Agreement.

SILICON VALLEY INNOVATIONS INC.  TECH VENTURE PARTNERS LLC
By: David Kim                    By: Jennifer Martinez
Title: Chief Executive Officer    Title: Managing Partner"""
    },
    
    "licensing_agreement_pharma_uk": {
        "title": "LICENSING AGREEMENT",
        "content": """This Licensing Agreement ("Agreement") is made on September 14, 2024, between Pharmaceutical Research Ltd., a company incorporated under the laws of England and Wales with its registered office in Cambridge, United Kingdom ("Licensor"), and Global Pharma Distribution plc, a public limited company incorporated under UK law with its headquarters in London, United Kingdom ("Licensee").

BACKGROUND
Licensor has developed proprietary pharmaceutical compounds and wishes to license certain rights to Licensee for commercialization in specified territories.

AGREEMENT TERMS

1. LICENSED PRODUCTS
Licensor hereby grants to Licensee an exclusive license to manufacture, market, and distribute the following pharmaceutical products:
- Cardiovascular medication compounds
- Diabetes treatment formulations
- Anti-inflammatory drug preparations

2. TERRITORY
The licensed territory shall include the United Kingdom, Ireland, and other European Union member states as mutually agreed.

3. INDUSTRY APPLICATION
All licensed products are specifically designed for the pharmaceutical and healthcare industries, including:
- Hospital and clinical use
- Retail pharmacy distribution
- Healthcare provider networks

4. REGULATORY COMPLIANCE
Licensee shall ensure all products comply with UK Medicines and Healthcare products Regulatory Agency (MHRA) requirements and EU pharmaceutical regulations.

5. ROYALTY PAYMENTS
Licensee shall pay Licensor a royalty of 12% of net sales revenue from licensed products.

6. DEVELOPMENT OBLIGATIONS
Licensee shall use commercially reasonable efforts to develop and market the licensed products within the territory.

7. QUALITY CONTROL
All products shall meet or exceed pharmaceutical industry quality standards and regulatory requirements.

8. GOVERNING LAW
This Agreement shall be governed by the laws of England and Wales. Disputes shall be subject to the jurisdiction of English courts.

9. TERM
This Agreement shall commence on the date first written above and continue for ten (10) years.

IN WITNESS WHEREOF, the parties have executed this Agreement.

PHARMACEUTICAL RESEARCH LTD.     GLOBAL PHARMA DISTRIBUTION PLC
By: Dr. Elizabeth Moore          By: James Wilson
Title: Chief Executive Officer   Title: Managing Director"""
    },
    
    "service_agreement_logistics_texas": {
        "title": "SERVICE AGREEMENT",
        "content": """This Service Agreement ("Agreement") is entered into on October 25, 2024, between Lone Star Logistics Inc., a Texas corporation with its principal place of business in Houston, Texas ("Service Provider"), and Industrial Supply Chain Corp., a Delaware corporation with operations in Dallas, Texas ("Client").

RECITALS
WHEREAS, Service Provider specializes in logistics and supply chain management services;
WHEREAS, Client requires comprehensive logistics support for its operations;

AGREEMENT

1. SERVICES
Service Provider shall provide the following logistics services:
- Warehousing and distribution management
- Transportation coordination
- Supply chain optimization
- Inventory management systems

2. INDUSTRY SPECIALIZATION
Services shall be tailored specifically for the manufacturing and industrial sectors, including:
- Automotive parts distribution
- Industrial equipment logistics
- Manufacturing supply chain support

3. GEOGRAPHIC COVERAGE
Services shall be provided primarily within Texas and the broader Southwest United States, with potential expansion to other regions as business needs require.

4. PERFORMANCE METRICS
Service Provider shall maintain the following performance standards:
- 99.5% on-time delivery rate
- 99.9% inventory accuracy
- 24/7 customer service availability

5. FACILITIES
Service Provider shall maintain warehouse facilities in Houston and Dallas, Texas, with a combined capacity of 500,000 square feet.

6. COMPENSATION
Client shall pay Service Provider monthly fees as specified in the attached fee schedule, plus reimbursement for direct expenses.

7. INSURANCE
Service Provider shall maintain comprehensive liability insurance coverage of not less than $5 million.

8. GOVERNING LAW
This Agreement shall be governed by the laws of the State of Texas. Any legal proceedings shall be brought in the courts of Harris County, Texas.

9. TERM
This Agreement shall commence on the date first written above and continue for two (2) years.

IN WITNESS WHEREOF, the parties have executed this Agreement.

LONE STAR LOGISTICS INC.        INDUSTRIAL SUPPLY CHAIN CORP.
By: Thomas Rodriguez            By: Patricia Johnson
Title: President                Title: Chief Operations Officer"""
    }
}

def create_docx_document(filename, title, content):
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

def create_pdf_document(filename, title, content):
    """Create a .pdf document with the given title and content."""
    doc = SimpleDocTemplate(filename, pagesize=letter)
    styles = getSampleStyleSheet()
    story = []
    
    # Create title style
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=16,
        spaceAfter=30,
        alignment=1  # Center alignment
    )
    
    # Add title
    story.append(Paragraph(title, title_style))
    story.append(Spacer(1, 12))
    
    # Add content
    paragraphs = content.split('\n\n')
    for para in paragraphs:
        if para.strip():
            story.append(Paragraph(para.strip(), styles['Normal']))
            story.append(Spacer(1, 6))
    
    # Build the PDF
    doc.build(story)
    print(f"Created: {filename}")

def main():
    """Generate all test documents in both .docx and .pdf formats."""
    
    # Create directory structure
    base_dir = "test_documents"
    batch1_dir = os.path.join(base_dir, "batch_1")
    batch2_dir = os.path.join(base_dir, "batch_2")
    
    os.makedirs(batch1_dir, exist_ok=True)
    os.makedirs(batch2_dir, exist_ok=True)
    
    # Define batch assignments
    batch1_docs = [
        "nda_techcorp_dubai",
        "msa_healthcare_london", 
        "franchise_agreement_oilgas_abudhabi",
        "supply_agreement_manufacturing_delaware",
        "consulting_agreement_fintech_singapore"
    ]
    
    batch2_docs = [
        "nda_biotech_newyork",
        "msa_energy_uae",
        "partnership_agreement_tech_california",
        "licensing_agreement_pharma_uk",
        "service_agreement_logistics_texas"
    ]
    
    print("Generating test documents...")
    print("=" * 50)
    
    # Generate Batch 1 documents
    print("\nGenerating Batch 1 documents:")
    for doc_name in batch1_docs:
        doc_info = DOCUMENTS[doc_name]
        
        # Create .docx version
        docx_filename = os.path.join(batch1_dir, f"{doc_name}.docx")
        create_docx_document(docx_filename, doc_info["title"], doc_info["content"])
        
        # Create .pdf version
        pdf_filename = os.path.join(batch1_dir, f"{doc_name}.pdf")
        create_pdf_document(pdf_filename, doc_info["title"], doc_info["content"])
    
    # Generate Batch 2 documents
    print("\nGenerating Batch 2 documents:")
    for doc_name in batch2_docs:
        doc_info = DOCUMENTS[doc_name]
        
        # Create .docx version
        docx_filename = os.path.join(batch2_dir, f"{doc_name}.docx")
        create_docx_document(docx_filename, doc_info["title"], doc_info["content"])
        
        # Create .pdf version
        pdf_filename = os.path.join(batch2_dir, f"{doc_name}.pdf")
        create_pdf_document(pdf_filename, doc_info["title"], doc_info["content"])
    
    print("\n" + "=" * 50)
    print("Document generation complete!")
    print(f"Created {len(batch1_docs) + len(batch2_docs)} documents in each format")
    print(f"Total files created: {(len(batch1_docs) + len(batch2_docs)) * 2}")
    print(f"\nDirectory structure:")
    print(f"{base_dir}/")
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