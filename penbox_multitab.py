#!/usr/bin/env python3
import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from anujscan.gui_multitab import PenBoxGUI
    from PyQt6.QtWidgets import QApplication
    
    app = QApplication(sys.argv)
    window = PenBoxGUI()
    window.show()
    sys.exit(app.exec())
    
except ImportError as e:
    print(f"Import error: {e}")
    print("Please install PyQt6: pip install PyQt6")
    input("Press Enter to exit...")
except Exception as e:
    print(f"Error: {e}")
    input("Press Enter to exit...")