# Movie Data Pipeline

### Overview
A simple ETL pipeline to extract movie data from CSV and OMDb API, clean & load into SQLite, and perform analysis via SQL queries.

### How to Run
1. Install dependencies  
   `pip install -r requirements.txt`
2. Run ETL pipeline  
   `python etl.py`
3. Run queries from `queries.sql` on the database `movies.db`.

### Design Choices
- SQLite used for simplicity
- pandas used for data handling
- SQLAlchemy for DB connection
- OMDb API for enrichment

### Challenges
- Some titles not found in OMDb (handled gracefully)
- Missing fields replaced with `None`
