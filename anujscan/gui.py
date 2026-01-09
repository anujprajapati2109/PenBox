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

class AnujScanGUI(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("🚀 PenBox - A Recon Toolkit")
        self.showMaximized()  # Open maximized by default
        self.setStyleSheet(self.get_dark_theme())
        
        self.worker = None
        self.scan_results = {}
        
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        
        self.create_widgets()
        self.setup_layout()
        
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
        QGroupBox {
            font-weight: bold;
            border: 2px solid #555;
            border-radius: 4px;
            margin-top: 10px;
            padding-top: 10px;
        }
        QGroupBox::title {
            subcontrol-origin: margin;
            left: 10px;
            padding: 0 5px 0 5px;
        }
        QProgressBar {
            border: 2px solid #555;
            border-radius: 8px;
            text-align: center;
            font-weight: bold;
            background-color: #2d2d2d;
            min-height: 25px;
        }
        QProgressBar::chunk {
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 #007acc, stop:0.5 #00aaff, stop:1 #007acc);
            border-radius: 6px;
        }
        """

    def create_widgets(self):
        # Title
        self.title_label = QLabel("🚀 PenBox - A Recon Toolkit")
        self.title_label.setFont(QFont("Arial", 24, QFont.Weight.Bold))
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # Input section
        self.target_input = QLineEdit()
        self.target_input.setPlaceholderText("Enter target domain/IP (e.g., example.com, 192.168.1.1)")
        self.target_input.returnPressed.connect(self.run_scan)
        
        self.module_select = QComboBox()
        self.module_select.addItems([
            "WHOIS Lookup", "Subdomain Scanner", "HTTP Headers",
            "Port Scanner", "SSL Certificate Checker", "Directory Brute-Forcer", "XSS Scanner"
        ])
        
        # Buttons
        self.scan_button = QPushButton("🔍 Run Scan")
        self.scan_button.clicked.connect(self.run_scan)
        
        self.stop_button = QPushButton("⏹ Stop")
        self.stop_button.clicked.connect(self.stop_scan)
        self.stop_button.setEnabled(False)
        
        self.clear_button = QPushButton("🗑 Clear")
        self.clear_button.clicked.connect(self.clear_output)
        
        self.save_button = QPushButton("💾 Save Results")
        self.save_button.clicked.connect(self.save_results)
        
        # Progress bar with animation
        self.progress_bar = QProgressBar()
        self.progress_bar.setVisible(False)
        self.progress_bar.setStyleSheet("""
            QProgressBar {
                border: 2px solid #555;
                border-radius: 8px;
                text-align: center;
                font-weight: bold;
                background-color: #2d2d2d;
            }
            QProgressBar::chunk {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #007acc, stop:1 #00aaff);
                border-radius: 6px;
            }
        """)
        
        # Animation label
        self.animation_label = QLabel()
        self.animation_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.animation_label.setVisible(False)
        
        # Create loading animation
        self.loading_timer = QTimer()
        self.loading_timer.timeout.connect(self.update_loading_animation)
        self.loading_frames = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]
        self.loading_index = 0
        
        # Status label
        self.status_label = QLabel("Ready")
        self.status_label.setStyleSheet("color: #00ff00; font-weight: bold;")
        
        # Tab widget for results
        self.tab_widget = QTabWidget()
        
        # Console output
        self.console_output = QTextEdit()
        self.console_output.setReadOnly(True)
        
        # Results display
        self.results_output = QTextEdit()
        self.results_output.setReadOnly(True)
        
        self.tab_widget.addTab(self.console_output, "Console")
        self.tab_widget.addTab(self.results_output, "Results")
        
        # Options group
        self.options_group = QGroupBox("Scan Options")
        self.create_options_widgets()

    def create_options_widgets(self):
        options_layout = QHBoxLayout()
        
        # Port range for port scanner
        self.port_range_label = QLabel("Port Range:")
        self.port_start = QSpinBox()
        self.port_start.setRange(1, 65535)
        self.port_start.setValue(1)
        self.port_end = QSpinBox()
        self.port_end.setRange(1, 65535)
        self.port_end.setValue(1000)
        
        # Threads
        self.threads_label = QLabel("Threads:")
        self.threads_spin = QSpinBox()
        self.threads_spin.setRange(1, 100)
        self.threads_spin.setValue(10)
        
        # Timeout
        self.timeout_label = QLabel("Timeout (s):")
        self.timeout_spin = QSpinBox()
        self.timeout_spin.setRange(1, 60)
        self.timeout_spin.setValue(5)
        
        options_layout.addWidget(self.port_range_label)
        options_layout.addWidget(self.port_start)
        options_layout.addWidget(QLabel("-"))
        options_layout.addWidget(self.port_end)
        options_layout.addWidget(self.threads_label)
        options_layout.addWidget(self.threads_spin)
        options_layout.addWidget(self.timeout_label)
        options_layout.addWidget(self.timeout_spin)
        options_layout.addStretch()
        
        self.options_group.setLayout(options_layout)
    
    def setup_layout(self):
        main_layout = QVBoxLayout()
        
        # Title
        main_layout.addWidget(self.title_label)
        main_layout.addSpacing(10)
        
        # Input section
        input_layout = QHBoxLayout()
        input_layout.addWidget(self.target_input, 3)
        input_layout.addWidget(self.module_select, 2)
        main_layout.addLayout(input_layout)
        
        # Options
        main_layout.addWidget(self.options_group)
        
        # Buttons
        button_layout = QHBoxLayout()
        button_layout.addWidget(self.scan_button)
        button_layout.addWidget(self.stop_button)
        button_layout.addWidget(self.clear_button)
        button_layout.addWidget(self.save_button)
        button_layout.addStretch()
        button_layout.addWidget(self.status_label)
        main_layout.addLayout(button_layout)
        
        # Progress bar and animation
        progress_layout = QHBoxLayout()
        progress_layout.addWidget(self.animation_label)
        progress_layout.addWidget(self.progress_bar)
        main_layout.addLayout(progress_layout)
        
        # Results area
        main_layout.addWidget(self.tab_widget)
        
        self.central_widget.setLayout(main_layout)

    def log(self, message):
        self.console_output.append(message)
        self.console_output.moveCursor(QTextCursor.MoveOperation.End)
        QApplication.processEvents()
    
    def update_status(self, message, color="#00ff00"):
        self.status_label.setText(message)
        self.status_label.setStyleSheet(f"color: {color}; font-weight: bold;")
    
    def get_scan_options(self, module_name):
        return {}  # Modules only accept target parameter
    
    def run_scan(self):
        target = self.target_input.text().strip()
        if not target:
            QMessageBox.warning(self, "Input Error", "Please enter a valid target domain or IP.")
            return
        
        if self.worker and self.worker.isRunning():
            QMessageBox.information(self, "Scan Running", "A scan is already in progress.")
            return
        
        module_index = self.module_select.currentIndex()
        module_name = self.module_select.currentText()
        
        modules = [
            whois_lookup.run, subdomain_scanner.run, http_headers.run,
            port_scanner.run, ssl_checker.run, dir_brute.run, xss_scanner.run
        ]
        
        if module_index >= len(modules):
            QMessageBox.warning(self, "Error", "Invalid module selected.")
            return
        
        module_func = modules[module_index]
        options = self.get_scan_options(module_name)
        
        # UI updates with animation
        self.scan_button.setEnabled(False)
        self.stop_button.setEnabled(True)
        self.progress_bar.setVisible(True)
        self.progress_bar.setRange(0, 0)  # Indeterminate progress
        self.animation_label.setVisible(True)
        self.loading_timer.start(100)  # Update every 100ms
        self.update_status("Scanning...", "#ffaa00")
        
        self.log(f"🚀 Starting {module_name} scan on {target}")
        self.log(f"Options: {options}")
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
        self.tab_widget.setCurrentIndex(1)  # Switch to results tab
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
        self.animation_label.setVisible(False)
        self.loading_timer.stop()
    
    def update_loading_animation(self):
        self.animation_label.setText(f"<font size='4'>{self.loading_frames[self.loading_index]} Scanning...</font>")
        self.loading_index = (self.loading_index + 1) % len(self.loading_frames)
    
    def clear_output(self):
        self.console_output.clear()
        self.results_output.clear()
        self.update_status("Ready", "#00ff00")
    
    def save_results(self):
        if not self.scan_results:
            QMessageBox.information(self, "No Results", "No scan results to save.")
            return
        
        try:
            filename = f"anujscan_results_{self.target_input.text().replace('.', '_')}.json"
            with open(filename, 'w') as f:
                json.dump(self.scan_results, f, indent=2)
            QMessageBox.information(self, "Saved", f"Results saved to {filename}")
            self.log(f"\n💾 Results saved to {filename}")
        except Exception as e:
            QMessageBox.critical(self, "Save Error", f"Failed to save results: {str(e)}")

def launch_gui():
    app = QApplication(sys.argv)
    app.setApplicationName("AnujScan Pro")
    app.setApplicationVersion("2.0")
    
    window = AnujScanGUI()
    window.show()
    
    sys.exit(app.exec())
