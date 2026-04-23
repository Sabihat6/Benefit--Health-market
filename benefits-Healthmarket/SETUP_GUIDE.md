# QUICK START GUIDE - Employee Benefits Marketplace

## System Requirements

- **Python 3.8+** (Download from https://www.python.org/downloads/)
- **Tkinter** - Built into Python (no separate installation needed)
- Windows, macOS, or Linux

## Installation

### Step 1: Verify Python Installation
```bash
python --version
```
Should show Python 3.8 or later

### Step 2: No Additional Dependencies Required!
The application uses only built-in Python libraries:
- `tkinter` - GUI framework (built-in)
- `sqlite3` - Database (built-in)

## Running the Application

### Option 1: Windows - Double-click launch script
1. Navigate to the project folder
2. Double-click `launch_app.bat`

### Option 2: Command Line (All Platforms)
```bash
cd path/to/benefits-marketplace
python main.py
```

### Option 3: Unix/Linux/macOS - Use shell script
```bash
cd path/to/benefits-marketplace
chmod +x launch_app.sh
./launch_app.sh
```

## Application Features

### 1. Browse Benefits Tab
- **Filter by Type**: Health, Dental, Vision, Life insurance
- **View Details**: See comprehensive coverage information
- **Compare Packages**: Select multiple packages to compare costs and coverage
- **Enroll in Package**: Register for selected benefit packages

### 2. Employee Directory Tab
- **Search Function**: Find employees by name or email
- **Company Filter**: View employees by company
- **Benefits Info**: See all enrolled benefits per employee
- **Cost Summary**: View total monthly benefit costs

### 3. Dashboard Tab
- **Real-time Statistics**: 
  - Number of companies
  - Number of insurance providers
  - Number of active employees  
  - Total benefit packages available

## Sample Data

The application launches with pre-loaded sample data:

**Companies:**
- TechCorp Solutions (500 employees, Technology)
- Financial Advisors Inc (300 employees, Finance)
- Healthcare Partners (800 employees, Healthcare)

**Insurance Providers:**
- Blue Cross Shield (Health Insurance)
- Dental Plus (Dental Insurance)
- Vision Care Pro (Vision Insurance)
- Life Guard Insurance (Life Insurance)

**Employees:**
- 5 sample employees across different companies with various roles

**Benefit Packages:**
- 7 sample packages offering Health, Dental, Vision, and Life coverage
- Monthly and annual pricing information
- Detailed coverage specifications

## Database

- **Type**: SQLite3 (data.db)
- **Location**: Project root directory  
- **Auto-created**: Database and tables are created automatically on first run
- **Sample Data**: Automatically populated on initial launch

## Troubleshooting

### Issue: "No module named 'tkinter'"

**Solution for Windows:**
- Tkinter should be included with Python
- If missing, reinstall Python and check "tcl/tk and IDLE" option during installation

**Solution for macOS:**
```bash
brew install tk
```

**Solution for Linux (Ubuntu/Debian):**
```bash
sudo apt-get install python3-tk
```

**Solution for Linux (Fedora):**
```bash
sudo dnf install python3-tkinter
```

### Issue: "Module 'sqlite3' not found"
- SQLite is built into Python, this shouldn't occur
- Verify Python installation is correct: `python -m sqlite3`

### Issue: "Cannot find file data.db"
- This is expected on first run; database is created automatically
- If persistent errors occur, delete the `data.db` file and restart

### Issue: Application window is small or text is hard to read
- Tkinter automatically scales for your screen
- Your system's font settings may affect appearance
- On high-DPI displays (4K), text may be very small - this is a Tkinter limitation

### Issue: Application is very slow
- On first run, sample data insertion may take a moment
- Subsequent runs should be instant
- If consistently slow, close other applications to free system resources

## Project File Description

| File | Purpose |
|------|---------|
| `main.py` | Application entry point - initializes database and launches GUI |
| `database.py` | SQLite database management, table schemas, and sample data |
| `models/employee.py` | Employee data class |
| `models/company.py` | Company data class |
| `models/provider.py` | Insurance provider data class |
| `models/benefit.py` | Benefit package data class |
| `ui/main_window.py` | Main application window with tabs |
| `ui/benefit_browser.py` | Benefits browsing and comparison interface |
| `ui/employee_view.py` | Employee directory interface |
| `data.db` | SQLite database file (created at runtime) |

## Extending the Application

### Add a New Feature
1. Create new UI file in `ui/` folder
2. Extend `ttk.Frame` for Tkinter compatibility
3. Add new tab in `main_window.py`

### Add Database Tables
1. Edit `database.py` in the `init_database()` function
2. Add your CREATE TABLE statement
3. Add population logic to `insert_sample_data()`

### Modify Sample Data
Edit `insert_sample_data()` in `database.py` to customize:
- Companies
- Providers
- Employees
- Benefit packages

## Performance Notes

- **Database**: SQLite handles up to millions of records efficiently
- **UI**: Tkinter is lightweight and responsive
- **Typical Performance**: 
  - App startup: < 1 second
  - Data loading: < 100ms
  - Employee search: Instant (< 50ms)
