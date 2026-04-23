# Employee Benefits Marketplace Desktop Application

A professional desktop application connecting consulting companies, insurance providers, and employees for accessing negotiated benefit packages.

## Quick Start

### Windows
1. Open Command Prompt/PowerShell in the project folder
2. Run: `python main.py`

### macOS/Linux
1. Open Terminal in the project folder  
2. Run: `python3 main.py`

## Requirements

- **Python 3.8+** (Tkinter is built-in, no additional packages required)
- No external dependencies to install

## Architecture

- **Tkinter**: Cross-platform desktop UI framework (built into Python)
- **SQLite**: Local database storage
- **Models**: Employee, Company, Provider, BenefitPackage
- **Features**: Employee benefit browsing, comparison, and employee directory

## Project Structure

```
benefits-marketplace/
├── main.py                 # Application entry point
├── database.py            # Database initialization and management
├── models/
│   ├── __init__.py
│   ├── employee.py
│   ├── company.py
│   ├── provider.py
│   └── benefit.py
├── ui/
│   ├── __init__.py
│   ├── main_window.py
│   ├── employee_view.py
│   └── benefit_browser.py
├── data.db               # SQLite database (created at runtime)
└── requirements.txt
```
