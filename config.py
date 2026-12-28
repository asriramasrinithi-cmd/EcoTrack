"""Database configuration for EcoTrack.

Set your MySQL password in the ECOTRACK_DB_PASSWORD environment
variable, or replace YOUR_PASSWORD below for local use only.
Never commit a real password to GitHub.
"""
import os

DB = {
    "host": os.environ.get("ECOTRACK_DB_HOST", "localhost"),
    "user": os.environ.get("ECOTRACK_DB_USER", "root"),
    "password": os.environ.get("ECOTRACK_DB_PASSWORD", "YOUR_PASSWORD"),
}
DB_NAME = os.environ.get("ECOTRACK_DB_NAME", "ecotrack")
