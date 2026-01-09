@echo off
cd /d "D:\temp as\PenBox"
python -c "
try:
    from anujscan.gui import launch_gui
    print('Starting PenBox GUI...')
    launch_gui()
except ImportError as e:
    print(f'Import error: {e}')
    print('Trying alternative launch...')
    import sys
    sys.path.append('.')
    from anujscan.gui import AnujScanGUI
    from PyQt6.QtWidgets import QApplication
    app = QApplication(sys.argv)
    window = AnujScanGUI()
    window.show()
    sys.exit(app.exec())
except Exception as e:
    print(f'Error: {e}')
    input('Press Enter to exit...')
"
pause