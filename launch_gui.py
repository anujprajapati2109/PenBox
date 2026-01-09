#!/usr/bin/env python3
"""
AnujScan Pro GUI Launcher
Simple script to launch the GUI interface
"""

if __name__ == "__main__":
    try:
        from anujscan.gui import launch_gui
        launch_gui()
    except ImportError as e:
        print(f"Error: Missing dependencies - {e}")
        print("Please install required packages:")
        print("pip install PyQt6")
    except Exception as e:
        print(f"Error launching GUI: {e}")