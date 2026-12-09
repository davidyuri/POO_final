"""Folha de estilo (QSS) da aplicação."""

ESTILO = """
QMainWindow, QWidget, QDialog {
    background: #f4f6fa;
    color: #1f2937;
    font-size: 13px;
}
QLabel { background: transparent; }
QLabel#titulo { font-size: 22px; font-weight: bold; color: #1e3a8a; }
QLabel#status { color: #6b7280; }

QTabWidget::pane {
    border: 1px solid #d5dbe5;
    border-radius: 8px;
    background: #ffffff;
}
QTabBar::tab {
    background: #e6eaf2;
    color: #4b5563;
    padding: 9px 22px;
    margin-right: 3px;
    border-top-left-radius: 8px;
    border-top-right-radius: 8px;
}
QTabBar::tab:selected { background: #ffffff; color: #1d4ed8; font-weight: bold; }
QTabBar::tab:hover:!selected { background: #dbe4f5; }

QPushButton {
    background: #2563eb;
    color: white;
    border: none;
    border-radius: 6px;
    padding: 7px 16px;
    font-weight: 600;
}
QPushButton:hover { background: #1d4ed8; }
QPushButton:pressed { background: #1e40af; }
QPushButton:disabled { background: #b6c0d4; color: #eef1f7; }
QPushButton[perigo="true"] { background: #dc2626; }
QPushButton[perigo="true"]:hover { background: #b91c1c; }

QTableWidget {
    background: #ffffff;
    alternate-background-color: #f3f6fc;
    gridline-color: #e5e9f2;
    border: 1px solid #d5dbe5;
    selection-background-color: #bfdbfe;
    selection-color: #111827;
}
QHeaderView::section {
    background: #1e3a8a;
    color: white;
    padding: 7px;
    border: none;
    font-weight: 600;
}

QLineEdit, QComboBox, QSpinBox, QDateTimeEdit {
    background: #ffffff;
    border: 1px solid #c3cbdb;
    border-radius: 6px;
    padding: 5px 8px;
}
QLineEdit:focus, QComboBox:focus, QSpinBox:focus, QDateTimeEdit:focus {
    border: 1px solid #2563eb;
}
QComboBox QAbstractItemView {
    background: #ffffff;
    color: #1f2937;
    selection-background-color: #bfdbfe;
    selection-color: #111827;
}

QListWidget {
    background: #ffffff;
    border: 1px solid #d5dbe5;
    border-radius: 6px;
}
QListWidget::item { padding: 6px; }
QListWidget::item:selected { background: #bfdbfe; color: #111827; }

QGroupBox {
    background: #ffffff;
    border: 1px solid #d5dbe5;
    border-radius: 8px;
    margin-top: 14px;
    padding: 12px;
    font-weight: bold;
}
QGroupBox::title {
    subcontrol-origin: margin;
    left: 12px;
    padding: 0 6px;
    color: #1e3a8a;
}
QStatusBar { color: #6b7280; }
"""