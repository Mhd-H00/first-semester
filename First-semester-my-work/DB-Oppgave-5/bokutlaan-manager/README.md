# bokutlaan-manager

## Overview
The Bokutlaan Manager is a web application built using Python and Flask that allows users to manage book loans. Users can add, edit, delete, and view loan entries in the "bokutlaan" database.

## Project Structure
```
bokutlaan-manager
├── src
│   ├── app.py
│   ├── database
│   │   ├── __init__.py
│   │   └── db_config.py
│   ├── models
│   │   ├── __init__.py
│   │   └── loan.py
│   ├── routes
│   │   ├── __init__.py
│   │   └── loan_routes.py
│   ├── templates
│   │   ├── base.html
│   │   ├── add_loan.html
│   │   ├── edit_loan.html
│   │   └── view_loans.html
│   └── static
│       └── css
│           └── style.css
├── requirements.txt
├── .env
└── README.md
```

## Setup Instructions
1. Clone the repository:
   ```
   git clone <repository-url>
   cd bokutlaan-manager
   ```

2. Create a virtual environment:
   ```
   python -m venv venv
   ```

3. Activate the virtual environment:
   - On Windows:
     ```
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```
     source venv/bin/activate
     ```

4. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

5. Set up your environment variables in the `.env` file. Make sure to include your database credentials.

6. Run the application:
   ```
   python src/app.py
   ```

## Usage
- Navigate to `http://localhost:5000` in your web browser to access the application.
- Use the provided forms to add, edit, or delete loan entries.
- View all loans in the "View Loans" section.

## License
This project is licensed under the MIT License.