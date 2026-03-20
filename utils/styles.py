from PyQt6.QtWidgets import QFrame, QTableWidget, QHeaderView, QAbstractItemView


APP_STYLE = """
/* ── Base ───────────────────────────────────────────────────── */
QWidget {
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 13px;
    color: #2c3e50;
}
QMainWindow { background-color: #f0f2f5; }

/* ── Sidebar ─────────────────────────────────────────────────── */
#sidebar {
    background-color: #1e2d40;
    min-width: 215px;
    max-width: 215px;
}
#brand_area {
    background-color: #192637;
    padding: 18px 16px;
}
#lbl_brand {
    color: #ffffff;
    font-size: 15px;
    font-weight: bold;
}
#lbl_period {
    color: #7f8fa4;
    font-size: 11px;
}
#nav_btn {
    background-color: transparent;
    color: #b0bec5;
    text-align: left;
    padding: 13px 18px;
    border: none;
    border-left: 3px solid transparent;
    border-radius: 0px;
    font-size: 13px;
}
#nav_btn:hover {
    background-color: #243447;
    color: #ecf0f1;
}
#nav_btn[active="true"] {
    background-color: #243447;
    color: #3498db;
    border-left: 3px solid #3498db;
    font-weight: bold;
}
#nav_btn_exit {
    background-color: transparent;
    color: #e74c3c;
    text-align: left;
    padding: 13px 18px;
    border: none;
    border-left: 3px solid transparent;
    border-radius: 0px;
    font-size: 13px;
}
#nav_btn_exit:hover {
    background-color: #2c1f1f;
    border-left: 3px solid #e74c3c;
}

/* ── Content area ────────────────────────────────────────────── */
#content_area { background-color: #f0f2f5; }

#page_title {
    font-size: 20px;
    font-weight: bold;
    color: #1e2d40;
}
#page_subtitle {
    font-size: 12px;
    color: #7f8fa4;
}

/* ── Buttons ─────────────────────────────────────────────────── */
QPushButton {
    background-color: #3498db;
    color: white;
    border: none;
    padding: 8px 18px;
    border-radius: 5px;
    font-size: 12px;
    font-weight: bold;
    min-height: 32px;
}
QPushButton:hover   { background-color: #2980b9; }
QPushButton:pressed { background-color: #2471a3; }
QPushButton:disabled { background-color: #bdc3c7; color: #95a5a6; }

#btn_danger          { background-color: #e74c3c; }
#btn_danger:hover    { background-color: #c0392b; }
#btn_warning         { background-color: #f39c12; }
#btn_warning:hover   { background-color: #e67e22; }
#btn_success         { background-color: #27ae60; }
#btn_success:hover   { background-color: #229954; }
#btn_secondary       { background-color: #7f8fa4; }
#btn_secondary:hover { background-color: #6c7a89; }

/* ── Tables ──────────────────────────────────────────────────── */
QTableWidget {
    background-color: white;
    border: 1px solid #dde2ea;
    border-radius: 8px;
    gridline-color: #f5f6fa;
    selection-background-color: #d6eaf8;
    selection-color: #1e2d40;
    outline: none;
}
QTableWidget::item {
    padding: 7px 12px;
    border-bottom: 1px solid #f5f6fa;
}
QTableWidget::item:selected {
    background-color: #d6eaf8;
    color: #1e2d40;
}
QHeaderView::section {
    background-color: #f8f9fc;
    color: #5d6d7e;
    padding: 9px 12px;
    border: none;
    border-bottom: 2px solid #dde2ea;
    font-weight: bold;
    font-size: 11px;
}

/* ── Form widgets ─────────────────────────────────────────────── */
QLineEdit, QSpinBox, QDoubleSpinBox, QComboBox {
    border: 1.5px solid #dde2ea;
    border-radius: 5px;
    padding: 7px 10px;
    background-color: white;
    font-size: 13px;
    min-width: 220px;
    min-height: 18px;
}
QLineEdit:focus, QSpinBox:focus,
QDoubleSpinBox:focus, QComboBox:focus {
    border: 1.5px solid #3498db;
}
QComboBox::drop-down { border: none; padding-right: 10px; }
QComboBox QAbstractItemView {
    background-color: white;
    border: 1px solid #bdc3c7;
    border-radius: 0px;
    padding: 4px;
    outline: none;
    selection-background-color: #d6eaf8;
    selection-color: #1e2d40;
    color: #2c3e50;
}
QComboBox QAbstractItemView::item {
    background-color: white;
    padding: 6px 10px;
    min-height: 24px;
}
QComboBox QAbstractItemView::item:hover {
    background-color: #eaf4fb;
    color: #1e2d40;
}

/* ── Text output ─────────────────────────────────────────────── */
QTextEdit {
    background-color: white;
    border: 1px solid #dde2ea;
    border-radius: 8px;
    padding: 14px;
    font-family: 'Consolas', 'Courier New', monospace;
    font-size: 12px;
    color: #2c3e50;
}

/* ── Dialogs ──────────────────────────────────────────────────── */
QDialog { background-color: #f8f9fc; }

/* ── Checkboxes & Radios ─────────────────────────────────────── */
QCheckBox, QRadioButton { spacing: 7px; color: #2c3e50; }
QCheckBox::indicator, QRadioButton::indicator { width: 15px; height: 15px; }

/* ── GroupBox ─────────────────────────────────────────────────── */
QGroupBox {
    border: 1px solid #dde2ea;
    border-radius: 6px;
    margin-top: 10px;
    padding-top: 10px;
    font-weight: bold;
    color: #5d6d7e;
}
QGroupBox::title {
    subcontrol-origin: margin;
    left: 10px;
    padding: 0 5px;
}

/* ── Scrollbars ───────────────────────────────────────────────── */
QScrollBar:vertical {
    border: none;
    background: #f0f2f5;
    width: 7px;
    border-radius: 4px;
}
QScrollBar::handle:vertical {
    background: #bdc3c7;
    border-radius: 4px;
    min-height: 20px;
}
QScrollBar::add-line:vertical,
QScrollBar::sub-line:vertical { height: 0px; }
"""


def make_separator() -> QFrame:
    """Línea horizontal divisora."""
    line = QFrame()
    line.setFrameShape(QFrame.Shape.HLine)
    line.setStyleSheet("background-color: #dde2ea; max-height: 1px;")
    return line


def make_table(headers: list[str]) -> QTableWidget:
    """Tabla estilizada con las columnas dadas."""
    t = QTableWidget()
    t.setColumnCount(len(headers))
    t.setHorizontalHeaderLabels(headers)
    t.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
    t.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
    t.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
    t.verticalHeader().setVisible(False)
    t.setAlternatingRowColors(True)
    t.setStyleSheet("QTableWidget { alternate-background-color: #f8f9fc; }")
    return t
