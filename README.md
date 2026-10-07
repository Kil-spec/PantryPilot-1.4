# PantryPilot  #

This is a REST API program for monitoring items. It is designed for a kitchen pantry. One can add or remove items, get items or list items that are expiring soon.

# Main features #

- add, view, update and delete items
- expiry-risk classification (Safe/Warning/Critical/Expired)
- list items that expire soon
- different exceptions are covered and handled (e.g. invalid quantity)

# Dependencies #
    "black>=26.5.1",
    "fastapi>=0.141.1",
    "httpx>=0.28.1",
    "mypy>=2.3.0",
    "pydantic>=2.13.4",
    "pydantic-settings>=2.15.0",
    "pytest>=9.1.1",
    "pytest-cov>=7.1.0",
    "pytest-mock>=3.15.1",
    "ruff>=0.16.2",
    "uvicorn>=0.38.0"

# Project structue #

01-src/pantrypilot: this builds the HTTP routes, the request and response schemas and manages the dependency wiring
- domain/ handels the core models, exceptions and the expiry policy
- repository/ is for the database access (SQLite)
- services/ manages the logic
- main.py is the FAST API app entrypoint

02-tests/:
- unit/ tests the domain, repository and the service layer
- interation/ tests if the API executes through HTTP

03-scripts/:
- seed_data.py populatyes the db with sample items

04-data/:
- creates a SQLite database file automatically

# Requirements #
- Python 3.11+

# Setup #
python3 -m venv .venv
source .venv/bin/activate

pip install -e . 

pip install uvicorn

# Run the program #

after loading the dependencies:
pip install -e . --break-system-packages

one need to run the app itself:
uvicorn pantrypilot.main:app --app-dir 01-src --reload --ws none

then open http://127.0.0.1:8000/docs to view the API explorer and try the program.

Run test with:
PYTHONPATH=01-src pytest 02-tests - v

This is just a personal learning project.