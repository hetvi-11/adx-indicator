# ADX Indicator Django Application

This Django application implements the ADX (Average Directional Index) technical indicator.

## Features

- Upload CSV file
- Compute ADX, +DI, and -DI
- Visualize indicators on a graph
- Download output CSV matching Excel solution

---

## Tech Stack

- Python 3.6+
- Django
- Pandas
- NumPy
- Matplotlib

---

## How to Run

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py runserver
