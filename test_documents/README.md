# Sample Documents for Testing

This directory contains sample legal documents for testing the Legal Intel Dashboard.

## Creating Test Documents

To test the system effectively, create documents with the following content patterns:

### 1. NDA Document (nda_dubai_tech.pdf)
Create a PDF with content like:
```
NON-DISCLOSURE AGREEMENT

This Non-Disclosure Agreement (NDA) is entered into between...
Governing Law: This agreement shall be governed by the laws of the United Arab Emirates.
Industry: Technology sector collaboration...
```

### 2. MSA Document (msa_london_healthcare.docx)
Create a DOCX with content like:
```
MASTER SERVICE AGREEMENT

This Master Service Agreement (MSA) is made between...
Governing Law: This agreement shall be governed by the laws of England and Wales.
Industry: Healthcare services and medical technology...
```

### 3. Franchise Agreement (franchise_agreement_oilgas.pdf)
Create a PDF with content like:
```
FRANCHISE AGREEMENT

This Franchise Agreement is entered into between...
Governing Law: This agreement shall be governed by the laws of the United Arab Emirates.
Industry: Oil and gas services and equipment...
```

## Expected Metadata Extraction

Based on the content above, the system should extract:

### Document 1: nda_dubai_tech.pdf
- Agreement Type: NDA
- Governing Law: UAE
- Geography: Middle East
- Industry: Technology

### Document 2: msa_london_healthcare.docx
- Agreement Type: MSA
- Governing Law: UK
- Geography: Europe
- Industry: Healthcare

### Document 3: franchise_agreement_oilgas.pdf
- Agreement Type: Franchise
- Governing Law: UAE
- Geography: Middle East
- Industry: Oil & Gas

## Testing Queries

Use these queries to test the natural language processing:

1. "Show me all NDAs"
2. "Find UAE law agreements"
3. "Technology contracts"
4. "Healthcare industry documents"
5. "Middle East agreements"
6. "UK jurisdiction contracts"
7. "Oil and gas contracts"

## File Formats Supported

- PDF (.pdf)
- DOCX (.docx)
- DOC (.doc)

## Tips for Testing

1. **Create realistic content**: Use actual legal language and terminology
2. **Include multiple keywords**: Add various industry and jurisdiction terms
3. **Test edge cases**: Try documents with minimal or conflicting metadata
4. **Check file sizes**: Test with both small and large documents
5. **Verify extraction**: Confirm that metadata is correctly extracted and displayed

## Sample Content Templates

### NDA Template
```
NON-DISCLOSURE AGREEMENT

This Non-Disclosure Agreement (the "Agreement") is entered into as of [Date] by and between [Company A] and [Company B].

1. CONFIDENTIAL INFORMATION
The parties acknowledge that they may receive confidential information...

2. GOVERNING LAW
This Agreement shall be governed by and construed in accordance with the laws of [Jurisdiction].

3. INDUSTRY CONTEXT
This agreement relates to [Industry] sector collaboration and technology sharing...
```

### MSA Template
```
MASTER SERVICE AGREEMENT

This Master Service Agreement (the "MSA") is made and entered into as of [Date] by and between [Company A] and [Company B].

1. SERVICES
Provider shall provide the following services to Client...

2. GOVERNING LAW
This MSA shall be governed by the laws of [Jurisdiction].

3. INDUSTRY SCOPE
Services provided under this agreement relate to [Industry] sector requirements...
```

Use these templates as a starting point for creating test documents with known metadata that can be verified in the dashboard. 