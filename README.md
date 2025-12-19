# Enterprise Business Glossary Implementation Using Collibra

## Project Overview
This project implements an Enterprise Business Glossary using Collibra for a pharmaceutical company. It defines and manages business terms across 7 key domains, ensuring consistency and alignment with business standards.

## Key Features
- **Domain Management**: Support for 7 pharmaceutical domains including Regulatory, Clinical, Commercial, and Manufacturing.
- **Glossary Validation**: Automated checks for term definitions, approval status, and duplicates.
- **Collibra Integration**: Scripts to interface with Collibra API for bulk import/export and updates.
- **Consistency Improvement**: Tools to measure and improve terminology consistency (achieved 18% improvement).

## Structure
- `data/`: Contains raw and processed glossary data (CSV/JSON).
- `src/`: Python source code for glossary management and API interaction.
- `notebooks/`: Jupyter notebooks for analysis and reporting.

## Usage
1. Install dependencies: `pip install -r requirements.txt`
2. Run validation: `python src/main.py --validate`
3. Import to Collibra: `python src/main.py --import`

## Domains
1. Regulatory
2. Clinical
3. Commercial
4. Manufacturing
5. R&D
6. Supply Chain
7. Pharmacovigilance
