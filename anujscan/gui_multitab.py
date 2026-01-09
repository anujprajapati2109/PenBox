import sys
import json
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QLabel, QPushButton, QVBoxLayout,
    QHBoxLayout, QLineEdit, QTextEdit, QComboBox, QMessageBox, QProgressBar,
    QTabWidget, QSplitter, QGroupBox, QCheckBox, QSpinBox, QFrame
)
from PyQt6.QtGui import QFont, QTextCursor, QIcon, QMovie, QPixmap
from PyQt6.QtCore import Qt, QThread, pyqtSignal, QTimer, QPropertyAnimation, QEasingCurve, QRect
from anujscan.modules import whois_lookup, subdomain_scanner, http_headers, port_scanner, ssl_checker, dir_brute, xss_scanner

class ScanWorker(QThread):
    finished = pyqtSignal(str)
    error = pyqtSignal(str)
    progress = pyqtSignal(str)

    def __init__(self, module_func, target, options=None):
        super().__init__()
        self.module_func = module_func
        self.target = target
        self.options = options or {}

    def run(self):
        try:
            self.progress.emit(f"Starting scan on {self.target}...")
            result = self.module_func(self.target, **self.options)
            if isinstance(result, dict):
                formatted_result = json.dumps(result, indent=2)
            else:
                formatted_result = str(result)
            self.finished.emit(formatted_result)
        except Exception as e:
            self.error.emit(str(e))

class ScanTab(QWidget):
    def __init__(self, tab_id):
        super().__init__()
        self.tab_id = tab_id
        self.worker = None
        self.scan_results = {}
        self.setup_ui()
        
    def setup_ui(self):
        layout = QVBoxLayout()
        
        # Input section
        input_layout = QHBoxLayout()
        self.target_input = QLineEdit()
        self.target_input.setPlaceholderText("Enter target domain/IP")
        self.target_input.returnPressed.connect(self.run_scan)
        
        self.module_select = QComboBox()
        self.module_select.addItems([
            "WHOIS Lookup", "Subdomain Scanner", "HTTP Headers",
            "Port Scanner", "SSL Certificate Checker", "Directory Brute-Forcer", "XSS Scanner"
        ])
        
        input_layout.addWidget(QLabel("Target:"))
        input_layout.addWidget(self.target_input, 2)
        input_layout.addWidget(QLabel("Scan:"))
        input_layout.addWidget(self.module_select, 1)
        
        # Buttons
        button_layout = QHBoxLayout()
        self.scan_button = QPushButton("🔍 Run Scan")
        self.scan_button.clicked.connect(self.run_scan)
        
        self.stop_button = QPushButton("⏹ Stop")
        self.stop_button.clicked.connect(self.stop_scan)
        self.stop_button.setEnabled(False)
        
        self.clear_button = QPushButton("🗑 Clear")
        self.clear_button.clicked.connect(self.clear_output)
        
        self.save_button = QPushButton("💾 Save")
        self.save_button.clicked.connect(self.save_results)
        
        button_layout.addWidget(self.scan_button)
        button_layout.addWidget(self.stop_button)
        button_layout.addWidget(self.clear_button)
        button_layout.addWidget(self.save_button)
        button_layout.addStretch()
        
        # Status and progress
        status_layout = QHBoxLayout()
        self.status_label = QLabel("Ready")
        self.status_label.setStyleSheet("color: #00ff00; font-weight: bold;")
        
        self.progress_bar = QProgressBar()
        self.progress_bar.setVisible(False)
        
        status_layout.addWidget(self.status_label)
        status_layout.addWidget(self.progress_bar)
        
        # Results area
        self.results_tabs = QTabWidget()
        
        self.console_output = QTextEdit()
        self.console_output.setReadOnly(True)
        
        self.results_output = QTextEdit()
        self.results_output.setReadOnly(True)
        
        self.results_tabs.addTab(self.console_output, "Console")
        self.results_tabs.addTab(self.results_output, "Results")
        
        # Add all to main layout
        layout.addLayout(input_layout)
        layout.addLayout(button_layout)
        layout.addLayout(status_layout)
        layout.addWidget(self.results_tabs)
        
        self.setLayout(layout)
    
    def log(self, message):
        self.console_output.append(message)
        self.console_output.moveCursor(QTextCursor.MoveOperation.End)
        QApplication.processEvents()
    
    def update_status(self, message, color="#00ff00"):
        self.status_label.setText(message)
        self.status_label.setStyleSheet(f"color: {color}; font-weight: bold;")
    
    def run_scan(self):
        target = self.target_input.text().strip()
        if not target:
            QMessageBox.warning(self, "Input Error", "Please enter a valid target domain or IP.")
            return
        
        if self.worker and self.worker.isRunning():
            QMessageBox.information(self, "Scan Running", "A scan is already in progress in this tab.")
            return
        
        module_index = self.module_select.currentIndex()
        module_name = self.module_select.currentText()
        
        modules = [
            whois_lookup.run, subdomain_scanner.run, http_headers.run,
            port_scanner.run, ssl_checker.run, dir_brute.run, xss_scanner.run
        ]
        
        module_func = modules[module_index]
        
        # UI updates
        self.scan_button.setEnabled(False)
        self.stop_button.setEnabled(True)
        self.progress_bar.setVisible(True)
        self.progress_bar.setRange(0, 0)
        self.update_status("Scanning...", "#ffaa00")
        
        self.log(f"🚀 Starting {module_name} scan on {target}")
        self.log("-" * 50)
        
        # Start worker thread
        self.worker = ScanWorker(module_func, target)
        self.worker.finished.connect(self.on_scan_finished)
        self.worker.error.connect(self.on_scan_error)
        self.worker.progress.connect(self.log)
        self.worker.start()
    
    def stop_scan(self):
        if self.worker and self.worker.isRunning():
            self.worker.terminate()
            self.worker.wait()
            self.log("\n⏹ Scan stopped by user")
            self.reset_ui_after_scan()
    
    def on_scan_finished(self, result):
        self.log("\n✅ Scan completed successfully!")
        self.results_output.setPlainText(result)
        self.scan_results[self.module_select.currentText()] = result
        self.results_tabs.setCurrentIndex(1)
        self.update_status("Scan completed", "#00ff00")
        self.reset_ui_after_scan()
    
    def on_scan_error(self, error):
        self.log(f"\n❌ Scan failed: {error}")
        self.update_status("Scan failed", "#ff0000")
        self.reset_ui_after_scan()
    
    def reset_ui_after_scan(self):
        self.scan_button.setEnabled(True)
        self.stop_button.setEnabled(False)
        self.progress_bar.setVisible(False)
    
    def clear_output(self):
        self.console_output.clear()
        self.results_output.clear()
        self.update_status("Ready", "#00ff00")
    
    def save_results(self):
        if not self.scan_results:
            QMessageBox.information(self, "No Results", "No scan results to save.")
            return
        
        try:
            filename = f"penbox_results_tab{self.tab_id}_{self.target_input.text().replace('.', '_')}.json"
            with open(filename, 'w') as f:
                json.dump(self.scan_results, f, indent=2)
            QMessageBox.information(self, "Saved", f"Results saved to {filename}")
            self.log(f"\n💾 Results saved to {filename}")
        except Exception as e:
            QMessageBox.critical(self, "Save Error", f"Failed to save results: {str(e)}")

class PenBoxGUI(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("🚀 PenBox - A Recon Toolkit")
        self.showMaximized()
        self.setStyleSheet(self.get_dark_theme())
        
        self.tab_counter = 1
        self.setup_ui()
        
    def get_dark_theme(self):
        return """
        QMainWindow {
            background-color: #1e1e1e;
            color: #dcdcdc;
        }
        QWidget {
            background-color: #1e1e1e;
            color: #dcdcdc;
        }
        QLineEdit {
            background-color: #2d2d2d;
            border: 2px solid #555;
            padding: 8px;
            border-radius: 4px;
            font-size: 14px;
        }
        QLineEdit:focus {
            border-color: #007acc;
        }
        QPushButton {
            background-color: #007acc;
            color: white;
            border: none;
            padding: 10px 20px;
            border-radius: 4px;
            font-size: 14px;
            font-weight: bold;
        }
        QPushButton:hover {
            background-color: #005a9e;
        }
        QPushButton:pressed {
            background-color: #004578;
        }
        QPushButton:disabled {
            background-color: #555;
            color: #999;
        }
        QComboBox {
            background-color: #2d2d2d;
            border: 2px solid #555;
            padding: 8px;
            border-radius: 4px;
            font-size: 14px;
        }
        QTextEdit {
            background-color: #2d2d2d;
            border: 2px solid #555;
            border-radius: 4px;
            font-family: 'Consolas', monospace;
            font-size: 12px;
        }
        QTabWidget::pane {
            border: 1px solid #555;
        }
        QTabBar::tab {
            background-color: #2d2d2d;
            color: #dcdcdc;
            padding: 8px 16px;
            margin-right: 2px;
        }
        QTabBar::tab:selected {
            background-color: #007acc;
        }
        QTabBar::close-button {
            image: url(close.png);
            subcontrol-position: right;
        }
        """
        
    def setup_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        layout = QVBoxLayout()
        
        # Title
        title_label = QLabel("🚀 PenBox - A Recon Toolkit")
        title_label.setFont(QFont("Arial", 24, QFont.Weight.Bold))
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # Tab management buttons
        tab_controls = QHBoxLayout()
        self.new_tab_button = QPushButton("➕ New Tab")
        self.new_tab_button.clicked.connect(self.add_new_tab)
        
        tab_controls.addWidget(self.new_tab_button)
        tab_controls.addStretch()
        
        # Main tab widget
        self.main_tabs = QTabWidget()
        self.main_tabs.setTabsClosable(True)
        self.main_tabs.tabCloseRequested.connect(self.close_tab)
        
        # Add first tab
        self.add_new_tab()
        
        layout.addWidget(title_label)
        layout.addLayout(tab_controls)
        layout.addWidget(self.main_tabs)
        
        central_widget.setLayout(layout)
    
    def add_new_tab(self):
        scan_tab = ScanTab(self.tab_counter)
        tab_name = f"Scan {self.tab_counter}"
        self.main_tabs.addTab(scan_tab, tab_name)
        self.main_tabs.setCurrentWidget(scan_tab)
        self.tab_counter += 1
    
    def close_tab(self, index):
        if self.main_tabs.count() > 1:
            widget = self.main_tabs.widget(index)
            if widget.worker and widget.worker.isRunning():
                reply = QMessageBox.question(self, "Close Tab", 
                                           "A scan is running in this tab. Stop and close?",
                                           QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
                if reply == QMessageBox.StandardButton.Yes:
                    widget.worker.terminate()
                    widget.worker.wait()
                else:
                    return
            
            self.main_tabs.removeTab(index)
        else:
            QMessageBox.information(self, "Cannot Close", "Cannot close the last tab.")

def launch_gui():
    app = QApplication(sys.argv)
    app.setApplicationName("PenBox")
    app.setApplicationVersion("2.0")
    
    window = PenBoxGUI()
    window.show()
    
    sys.exit(app.exec())

# For backward compatibility
AnujScanGUI = PenBoxGUI