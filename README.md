# SupportSphere AI

A customer support web application built with Python Flask and SQLite.

## Features
- Customer support assistant (rule-based demo)
- Order tracking
- Complaint registration
- Admin complaint dashboard
- Responsive interface

## Run locally
pip install -r requirements.txt
python app.py

Open http://127.0.0.1:5000

## Deployment
Deploy on Render using:
Build command: pip install -r requirements.txt
Start command: gunicorn app:app
