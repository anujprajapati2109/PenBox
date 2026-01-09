@echo off
cd /d "D:\temp as\PenBox"
python -c "import sys; sys.path.insert(0, '.'); from anujscan.gui import AnujScanGUI; from PyQt6.QtWidgets import QApplication; app = QApplication(sys.argv); window = AnujScanGUI(); window.show(); sys.exit(app.exec())"
pause