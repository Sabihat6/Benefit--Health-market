"""Employee Benefits Marketplace Desktop Application Entry Point."""

from database import init_database, insert_sample_data
from ui.main_window import MainWindow


def main():
    """Initialize and run the application."""
    # Initialize database
    init_database()
    insert_sample_data()
    
    # Create and run application
    app = MainWindow()
    app.mainloop()


if __name__ == "__main__":
    main()
