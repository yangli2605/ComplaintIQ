"""Data loader and preprocessor for complaints data."""
import pandas as pd
import numpy as np
from pathlib import Path
from typing import List, Tuple


class ComplaintsDataLoader:
    """Load and preprocess complaints data from CSV."""
    
    def __init__(self, csv_path: str):
        """Initialize data loader with path to complaints CSV."""
        self.csv_path = Path(csv_path)
        self.df = None
        self.complaints = []
        self.products = []
    
    def load_data(self) -> pd.DataFrame:
        """Load complaints data from CSV file."""
        print(f"Loading data from {self.csv_path}...")
        self.df = pd.read_csv(self.csv_path)
        print(f"Loaded {len(self.df)} complaints")
        print(f"Columns: {self.df.columns.tolist()}")
        return self.df
    
    def preprocess(self, min_length: int = 50) -> List[str]:
        """
        Preprocess complaints data.
        
        Args:
            min_length: Minimum narrative length to include
            
        Returns:
            List of cleaned complaint narratives
        """
        if self.df is None:
            self.load_data()
        
        # Clean narratives: remove NaN, strip whitespace, filter by length
        narratives = self.df['narrative'].fillna('').str.strip()
        narratives = narratives[narratives.str.len() >= min_length].tolist()
        
        print(f"Processed {len(narratives)} complaints (filtered by min_length={min_length})")
        self.complaints = narratives
        
        # Store product info if available
        if 'product' in self.df.columns:
            self.products = self.df['product'].tolist()
        
        return narratives
    
    def get_complaints_with_metadata(self) -> List[Tuple[str, str]]:
        """Get complaints with their product categories."""
        if self.df is None:
            self.load_data()
        
        if self.products:
            return list(zip(self.complaints, self.products[:len(self.complaints)]))
        return [(complaint, "") for complaint in self.complaints]
    
    def get_statistics(self) -> dict:
        """Get data statistics."""
        if self.df is None:
            self.load_data()
        
        stats = {
            "total_complaints": len(self.df),
            "products": self.df['product'].unique().tolist() if 'product' in self.df.columns else [],
            "complaints_per_product": self.df['product'].value_counts().to_dict() if 'product' in self.df.columns else {}
        }
        return stats


if __name__ == "__main__":
    loader = ComplaintsDataLoader("data/raw/complaints.csv")
    loader.load_data()
    complaints = loader.preprocess()
    print(f"\nFirst complaint (truncated): {complaints[0][:200]}...")
    
    stats = loader.get_statistics()
    print(f"\nStatistics: {stats}")
