# SupportSphere Architecture

## Overview
SupportSphere is a Flask-based customer support platform for Tomato Live users to raise and track support tickets.

## Tech Stack
- Backend: Python, Flask, Gunicorn
- Frontend: HTML, CSS
- Database: In-memory ticket storage
- Deployment: Render

## Flow
User opens home page -> submits support ticket -> ticket is stored in backend -> admin views all tickets on /admin page.

## Routes
- / - Home page
- /submit - Create support ticket
- /admin - View all tickets

## Future Work
Add database, user login, AI auto-reply and ticket status tracking.
