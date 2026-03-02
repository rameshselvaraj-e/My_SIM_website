# ServerVault — Server Inventory Management System

A full-featured server inventory management web app built with **Flask + MySQL**.

## Features
- ✅ Dashboard with live stats (total / online / offline / maintenance)
- ✅ Full CRUD — Create, Read, Update, Delete servers
- ✅ Status filtering (Online / Offline / Maintenance)
- ✅ Search across name, IP, OS, location, owner
- ✅ Detailed server view page
- ✅ Flash notifications for all actions
- ✅ Dark industrial UI with animated status badges

## Project Structure
```
server_inventory/
├── app.py                   # Flask application & routes
├── schema.sql               # MySQL database schema + sample data
├── requirements.txt
└── templates/
    ├── base.html            # Shared layout + navbar
    ├── index.html           # Dashboard
    ├── add_server.html      # Add server form
    ├── edit_server.html     # Edit server form
    ├── view_server.html     # Server detail view
    └── search_results.html  # Search results
```

## Setup & Run

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Set up MySQL database
```bash
mysql -u root -p < schema.sql
```

### 3. Configure database credentials
Edit `app.py` and update the `DB_CONFIG` block:
```python
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'your_password',  # ← change this
    'database': 'server_inventory'
}
```

### 4. Run the app
```bash
python app.py
```

Open your browser at: **http://localhost:5000**

## CRUD Operations
| Operation | URL              | Method |
|-----------|------------------|--------|
| List all  | `/`              | GET    |
| Add form  | `/add`           | GET    |
| Add server| `/add`           | POST   |
| View      | `/view/<id>`     | GET    |
| Edit form | `/edit/<id>`     | GET    |
| Update    | `/edit/<id>`     | POST   |
| Delete    | `/delete/<id>`   | POST   |
| Search    | `/search?q=...`  | GET    |

