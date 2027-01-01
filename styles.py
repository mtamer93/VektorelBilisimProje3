APP_STYLE = """
QWidget {
    background-color: #f4f6f9;
    color: #263238;
    font-family: Arial;
    font-size: 13px;
}

QMainWindow {
    background-color: #f4f6f9;
}

QLabel {
    color: #263238;
}

QLineEdit {
    background-color: white;
    border: 1px solid #dce1e8;
    border-radius: 6px;
    padding: 9px;
    min-height: 20px;
}

QPushButton {
    background-color: #2563eb;
    color: white;
    border: none;
    border-radius: 6px;
    padding: 10px 16px;
    font-weight: bold;
}

QPushButton:hover {
    background-color: #1d4ed8;
}

QTableWidget {
    background-color: white;
    border: 1px solid #e0e5ec;
    border-radius: 8px;
    gridline-color: #edf0f4;
    selection-background-color: #dbeafe;
    selection-color: #1e3a8a;
}

QHeaderView::section {
    background-color: #e9eef5;
    padding: 10px;
    border: none;
    font-weight: bold;
}

QTabWidget::pane {
    border: 1px solid #e0e5ec;
    background: white;
}

QTabBar::tab {
    padding: 12px 20px;
    background: #e9eef5;
}

QTabBar::tab:selected {
    background: #2563eb;
    color: white;
}
"""