import re
from typing import Dict, Any

class MetadataExtractor:
    def __init__(self):
        # Define keyword mappings for metadata extraction
        self.agreement_types = {
            'NDA': ['non-disclosure', 'nda', 'confidentiality', 'non disclosure'],
            'MSA': ['master service', 'msa', 'master services agreement'],
            'Franchise': ['franchise', 'franchisee', 'franchisor'],
            'Employment': ['employment', 'employee', 'staff', 'personnel'],
            'License': ['license', 'licensing', 'licensor', 'licensee'],
            'Purchase': ['purchase', 'sale', 'buy', 'sell', 'acquisition'],
            'Lease': ['lease', 'rental', 'tenancy', 'landlord', 'tenant']
        }
        
        self.jurisdictions = {
            'UAE': ['uae', 'united arab emirates', 'dubai', 'abu dhabi', 'emirates'],
            'UK': ['uk', 'united kingdom', 'england', 'london', 'british'],
            'Delaware': ['delaware', 'de', 'delaware law'],
            'New York': ['new york', 'ny', 'new york law'],
            'California': ['california', 'ca', 'california law'],
            'Singapore': ['singapore', 'sg', 'singapore law'],
            'Hong Kong': ['hong kong', 'hk', 'hong kong law']
        }
        
        self.geographies = {
            'Middle East': ['middle east', 'gulf', 'arab', 'saudi', 'qatar', 'kuwait'],
            'Europe': ['europe', 'european', 'eu', 'european union'],
            'Asia': ['asia', 'asian', 'pacific', 'apac'],
            'North America': ['north america', 'america', 'usa', 'canada'],
            'Africa': ['africa', 'african', 'kenya', 'nigeria', 'south africa']
        }
        
        self.industries = {
            'Technology': ['technology', 'tech', 'software', 'it', 'digital'],
            'Healthcare': ['healthcare', 'medical', 'pharmaceutical', 'health'],
            'Oil & Gas': ['oil', 'gas', 'petroleum', 'energy', 'hydrocarbon'],
            'Finance': ['finance', 'financial', 'banking', 'fintech', 'investment'],
            'Manufacturing': ['manufacturing', 'industrial', 'production', 'factory'],
            'Real Estate': ['real estate', 'property', 'construction', 'development'],
            'Retail': ['retail', 'commerce', 'e-commerce', 'shopping']
        }
    
    def extract_metadata(self, text: str) -> Dict[str, Any]:
        """
        Extract metadata from document text using keyword matching
        """
        text_lower = text.lower()
        
        # Extract agreement type
        agreement_type = self._extract_category(text_lower, self.agreement_types)
        
        # Extract jurisdiction
        governing_law = self._extract_category(text_lower, self.jurisdictions)
        
        # Extract geography
        geography = self._extract_category(text_lower, self.geographies)
        
        # Extract industry
        industry = self._extract_category(text_lower, self.industries)
        
        return {
            'agreement_type': agreement_type,
            'governing_law': governing_law,
            'geography': geography,
            'industry': industry
        }
    
    def _extract_category(self, text: str, category_map: Dict[str, list]) -> str:
        """
        Extract the most likely category based on keyword frequency
        """
        category_scores = {}
        
        for category, keywords in category_map.items():
            score = 0
            for keyword in keywords:
                # Count occurrences of the keyword
                count = len(re.findall(r'\b' + re.escape(keyword) + r'\b', text))
                score += count
            
            if score > 0:
                category_scores[category] = score
        
        # Return the category with the highest score, or None if no matches
        if category_scores:
            return max(category_scores, key=category_scores.get)
        return None 