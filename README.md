# Waste Food Management System

A beginner-friendly Flask + SQLite web application for posting surplus food donations and claiming available donations.

## Features
- Add a food donation with donor, food name, quantity, pickup location and safe collection deadline.
- View all donations and summary counts.
- Claim an available donation.
- Delete a donation listing.
- SQLite database is created automatically.

## Requirements
- Python 3.9+
- pip

## Run on Windows
1. Extract this folder.
2. Open the folder in VS Code.
3. Open Terminal in VS Code and run:

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

4. Open http://127.0.0.1:5000 in your browser.

If `python` does not work, try `py app.py`.

## Project structure
```
waste_food_management_system/
  app.py
  requirements.txt
  README.md
  templates/
    index.html
  static/
    style.css
```

## Database
SQLite creates `waste_food.db` automatically the first time the app starts.

## Important safety note
This is an educational prototype, not a food-safety certification system. Only donate food that has been safely prepared and stored. Check local food-safety requirements, allergens, temperature control and collection deadlines before real-world distribution. Add authentication and authorization before deploying publicly.
