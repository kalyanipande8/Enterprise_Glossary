import argparse
import logging
from src.glossary_manager import GlossaryManager
from src.collibra_client import CollibraClient

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def main():
    parser = argparse.ArgumentParser(description="Enterprise Business Glossary Manager")
    parser.add_argument('--validate', action='store_true', help="Validate glossary data")
    parser.add_argument('--import-collibra', action='store_true', help="Import terms to Collibra")
    parser.add_argument('--stats', action='store_true', help="Show glossary statistics")
    
    args = parser.parse_args()
    
    manager = GlossaryManager('data/glossary_terms.csv')
    manager.load_data()

    if args.validate:
        logging.info("Starting validation...")
        score = manager.check_consistency()
        print(f"Validation Complete. Consistency Score: {score:.2f}%")

    if args.stats:
        stats = manager.get_stats()
        print("\nGlossary Statistics:")
        print(f"Total Terms: {stats['total_terms']}")
        print("\nTerms by Domain:")
        for domain, count in stats['by_domain'].items():
            print(f"  {domain}: {count}")
        print("\nTerms by Status:")
        for status, count in stats['by_status'].items():
            print(f"  {status}: {count}")

    if args.import_collibra:
        logging.info("Connecting to Collibra...")
        client = CollibraClient("https://collibra.example.com", "user", "pass")
        # Logic to iterate over dataframe and create assets would go here
        logging.info("Import process started (Mock)...")
        for index, row in manager.df.iterrows():
            client.create_asset(row['Term'], row['Domain'], row['Definition'])

if __name__ == "__main__":
    main()
