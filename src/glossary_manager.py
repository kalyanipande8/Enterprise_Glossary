import pandas as pd
from src.domains import PharmaDomain
import logging

class GlossaryManager:
    def __init__(self, data_path):
        self.data_path = data_path
        self.df = None
        self.logger = logging.getLogger(__name__)

    def load_data(self):
        """Loads glossary data from CSV."""
        try:
            self.df = pd.read_csv(self.data_path)
            self.logger.info(f"Loaded {len(self.df)} terms from {self.data_path}")
        except Exception as e:
            self.logger.error(f"Error loading data: {e}")

    def validate_domains(self):
        """Checks if all terms belong to valid domains."""
        valid_domains = PharmaDomain.list_all()
        invalid_terms = self.df[~self.df['Domain'].isin(valid_domains)]
        
        if not invalid_terms.empty:
            self.logger.warning(f"Found {len(invalid_terms)} terms with invalid domains.")
            return invalid_terms
        return pd.DataFrame()

    def check_consistency(self):
        """
        Checks for consistency issues like duplicate terms or missing definitions.
        Returns a consistency score (percentage of valid terms).
        """
        total_terms = len(self.df)
        if total_terms == 0:
            return 0.0

        # Check 1: Missing Definitions
        missing_defs = self.df['Definition'].isnull().sum()
        
        # Check 2: Duplicate Terms
        duplicates = self.df.duplicated(subset=['Term'], keep=False).sum()

        # Check 3: Invalid Domains
        invalid_domains = len(self.validate_domains())

        issues = missing_defs + duplicates + invalid_domains
        consistency_score = ((total_terms - issues) / total_terms) * 100
        
        self.logger.info(f"Consistency Score: {consistency_score:.2f}%")
        return consistency_score

    def get_stats(self):
        """Returns statistics about the glossary."""
        return {
            "total_terms": len(self.df),
            "by_domain": self.df['Domain'].value_counts().to_dict(),
            "by_status": self.df['Status'].value_counts().to_dict()
        }
