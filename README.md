# Vistaflyer Membership Manager

A lightweight Tkinter desktop application for managing airline-style membership tiers. Users can create Basic, Silver, or Gold members, record earned miles, view tier benefits, and review the members created during the current session.

## Features

- Simple graphical interface built with Python Tkinter
- Basic, Silver, and Gold membership classes
- Tier-specific discounts and benefit descriptions
- Input validation for earned miles
- In-memory member listing
- Logging for application events and validation errors

## Run locally

```bash
python main.py
```

Python's Tkinter package must be available on the system. The application stores members in memory for the current run; it does not connect to an airline or external service.

## Project structure

- `main.py` — GUI and application flow
- `member.py` — membership domain classes and tier behavior

## Author

Redwan Ibney Hasan
