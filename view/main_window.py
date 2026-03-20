from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QHBoxLayout, QVBoxLayout,
    QPushButton, QLabel, QStackedWidget, QFrame, QMessageBox, QApplication
)
from PyQt6.QtGui import QFont
from PyQt6.QtCore import Qt
from utils.constants import PERIODO
from view.pages import EstudiantesPage, AsignaturasPage, MatriculasPage, ReportesPage


class MainWindow(QMainWindow):

    def __init__(self, controller):
        super().__init__()
        self.controller = controller
        self.setWindowTitle(f"Sistema Academico  ·  Periodo {PERIODO[0]}-{PERIODO[1]}")
        self.setMinimumSize(980, 640)
        self.resize(1160, 720)
        self._build()

    def _build(self):
        central = QWidget()
        self.setCentralWidget(central)
        root = QHBoxLayout(central)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        # ── Sidebar ──────────────────────────────────────────────
        sidebar = QWidget()
        sidebar.setObjectName("sidebar")
        sidebar.setFixedWidth(215)
        sb_lay = QVBoxLayout(sidebar)
        sb_lay.setContentsMargins(0, 0, 0, 0)
        sb_lay.setSpacing(0)

        # Brand / logo area
        brand = QWidget()
        brand.setObjectName("brand_area")
        brand.setStyleSheet("background-color: #192637; padding: 0px;")
        br_lay = QVBoxLayout(brand)
        br_lay.setContentsMargins(16, 20, 16, 18)
        br_lay.setSpacing(4)
        lbl_b = QLabel("Sistema\nAcademico")
        lbl_b.setObjectName("lbl_brand")
        lbl_b.setFont(QFont("Segoe UI", 14, QFont.Weight.Bold))
        lbl_p = QLabel(f"Periodo {PERIODO[0]}-{PERIODO[1]}")
        lbl_p.setObjectName("lbl_period")
        br_lay.addWidget(lbl_b)
        br_lay.addWidget(lbl_p)
        sb_lay.addWidget(brand)

        sep = QFrame()
        sep.setFrameShape(QFrame.Shape.HLine)
        sep.setStyleSheet("background-color:#243447; max-height:1px; margin:0px;")
        sb_lay.addWidget(sep)

        # Botones de navegacion
        nav_items = [
            ("   Estudiantes",  0),
            ("   Asignaturas",  1),
            ("   Matriculas",   2),
            ("   Reportes",     3),
        ]
        self._nav_btns = []
        for label, idx in nav_items:
            btn = QPushButton(label)
            btn.setObjectName("nav_btn")
            btn.setProperty("active", "false")
            btn.setFixedHeight(46)
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            btn.clicked.connect(lambda _=False, i=idx: self._ir_a(i))
            sb_lay.addWidget(btn)
            self._nav_btns.append(btn)

        sb_lay.addStretch()

        btn_exit = QPushButton("Salir")
        btn_exit.setObjectName("nav_btn_exit")
        btn_exit.setFixedHeight(46)
        btn_exit.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_exit.clicked.connect(self._salir)
        sb_lay.addWidget(btn_exit)

        # ── Stack de paginas ──────────────────────────────────────
        self.stack = QStackedWidget()
        self.stack.setObjectName("content_area")

        self.pg_est  = EstudiantesPage(self.controller)
        self.pg_asig = AsignaturasPage(self.controller)
        self.pg_mat  = MatriculasPage(self.controller)
        self.pg_rep  = ReportesPage(self.controller)

        for pg in (self.pg_est, self.pg_asig, self.pg_mat, self.pg_rep):
            self.stack.addWidget(pg)

        root.addWidget(sidebar)
        root.addWidget(self.stack)

        self._ir_a(0)

    def _ir_a(self, index: int):
        self.stack.setCurrentIndex(index)
        pages = [self.pg_est, self.pg_asig, self.pg_mat, self.pg_rep]
        for i, btn in enumerate(self._nav_btns):
            btn.setProperty("active", "true" if i == index else "false")
            btn.style().unpolish(btn)
            btn.style().polish(btn)
        pages[index].refresh()

    def _salir(self):
        resp = QMessageBox.question(
            self, "Salir del sistema",
            "Guardar datos y cerrar?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if resp == QMessageBox.StandardButton.Yes:
            self.controller.data.guardar()
            QApplication.quit()
