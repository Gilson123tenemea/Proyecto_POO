from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QFormLayout,
    QLabel, QLineEdit, QPushButton, QSpinBox,
    QDoubleSpinBox, QComboBox, QMessageBox
)
from PyQt6.QtCore import Qt
from utils.validators import validar_email, validar_cedula
from utils.styles import make_separator


class DialogEstudiante(QDialog):

    def __init__(self, parent=None, estudiante=None, carreras=None):
        super().__init__(parent)
        self._editando = estudiante is not None
        self.setWindowTitle("Editar Estudiante" if self._editando else "Registrar Estudiante")
        self.setMinimumWidth(430)
        self.setModal(True)

        lay = QVBoxLayout(self)
        lay.setSpacing(14)
        lay.setContentsMargins(24, 20, 24, 20)

        lbl = QLabel("Datos del Estudiante")
        lbl.setStyleSheet("font-size:16px; font-weight:bold; color:#1e2d40;")
        lay.addWidget(lbl)
        lay.addWidget(make_separator())

        form = QFormLayout()
        form.setSpacing(11)
        form.setLabelAlignment(Qt.AlignmentFlag.AlignRight)

        self.txt_cedula  = QLineEdit()
        self.txt_cedula.setPlaceholderText("Ej: 0912345678")
        self.txt_cedula.setMaxLength(13)

        self.txt_nombre  = QLineEdit()
        self.txt_nombre.setPlaceholderText("Nombre completo")

        self.spn_edad    = QSpinBox()
        self.spn_edad.setRange(15, 100)
        self.spn_edad.setValue(18)

        self.cmb_carrera = QComboBox()
        self.cmb_carrera.setEditable(True)
        self.cmb_carrera.setPlaceholderText("Seleccione o escriba...")
        for c in sorted(carreras or []):
            self.cmb_carrera.addItem(c)

        self.txt_email = QLineEdit()
        self.txt_email.setPlaceholderText("correo@gmail.com")

        form.addRow("Cedula *",  self.txt_cedula)
        form.addRow("Nombre *",  self.txt_nombre)
        form.addRow("Edad *",    self.spn_edad)
        form.addRow("Carrera *", self.cmb_carrera)
        form.addRow("Email *",   self.txt_email)
        lay.addLayout(form)

        if estudiante:
            self.txt_cedula.setText(estudiante.cedula)
            self.txt_cedula.setEnabled(False)
            self.txt_nombre.setText(estudiante.nombre)
            self.spn_edad.setValue(estudiante.edad)
            self.cmb_carrera.setCurrentText(estudiante.carrera)
            self.txt_email.setText(estudiante.email)

        lay.addWidget(make_separator())
        row = QHBoxLayout(); row.addStretch()
        btn_cancel = QPushButton("Cancelar"); btn_cancel.setObjectName("btn_secondary")
        btn_ok = QPushButton("Guardar" if self._editando else "Registrar")
        btn_ok.setObjectName("btn_success")
        btn_cancel.clicked.connect(self.reject)
        btn_ok.clicked.connect(self._validar)
        row.addWidget(btn_cancel); row.addWidget(btn_ok)
        lay.addLayout(row)

    def _validar(self):
        if not self._editando and not validar_cedula(self.txt_cedula.text().strip()):
            QMessageBox.warning(self, "Error", "Cedula invalida (6-13 digitos numericos).")
            return
        if not self.txt_nombre.text().strip():
            QMessageBox.warning(self, "Error", "El nombre no puede estar vacio.")
            return
        if not self.cmb_carrera.currentText().strip():
            QMessageBox.warning(self, "Error", "La carrera no puede estar vacia.")
            return
        if not validar_email(self.txt_email.text().strip()):
            QMessageBox.warning(self, "Error", "Formato de email invalido.")
            return
        self.accept()

    def get_datos(self) -> dict:
        return {
            "cedula":  self.txt_cedula.text().strip(),
            "nombre":  self.txt_nombre.text().strip(),
            "edad":    self.spn_edad.value(),
            "carrera": self.cmb_carrera.currentText().strip(),
            "email":   self.txt_email.text().strip(),
        }


class DialogAsignatura(QDialog):

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Registrar Asignatura")
        self.setMinimumWidth(400)
        self.setModal(True)

        lay = QVBoxLayout(self)
        lay.setSpacing(14)
        lay.setContentsMargins(24, 20, 24, 20)

        lbl = QLabel("Datos de la Asignatura")
        lbl.setStyleSheet("font-size:16px; font-weight:bold; color:#1e2d40;")
        lay.addWidget(lbl)
        lay.addWidget(make_separator())

        form = QFormLayout()
        form.setSpacing(11)
        form.setLabelAlignment(Qt.AlignmentFlag.AlignRight)

        self.txt_codigo  = QLineEdit()
        self.txt_codigo.setPlaceholderText("Ej: MAT101")
        self.txt_codigo.setMaxLength(10)

        self.txt_nombre  = QLineEdit()
        self.txt_nombre.setPlaceholderText("Nombre de la asignatura")

        self.txt_docente = QLineEdit()
        self.txt_docente.setPlaceholderText("Nombre del docente")

        self.spn_cred    = QSpinBox()
        self.spn_cred.setRange(1, 10)
        self.spn_cred.setValue(3)

        form.addRow("Codigo *",   self.txt_codigo)
        form.addRow("Nombre *",   self.txt_nombre)
        form.addRow("Docente *",  self.txt_docente)
        form.addRow("Creditos *", self.spn_cred)
        lay.addLayout(form)

        lay.addWidget(make_separator())
        row = QHBoxLayout(); row.addStretch()
        btn_cancel = QPushButton("Cancelar"); btn_cancel.setObjectName("btn_secondary")
        btn_ok = QPushButton("Registrar"); btn_ok.setObjectName("btn_success")
        btn_cancel.clicked.connect(self.reject)
        btn_ok.clicked.connect(self._validar)
        row.addWidget(btn_cancel); row.addWidget(btn_ok)
        lay.addLayout(row)

    def _validar(self):
        if not self.txt_codigo.text().strip():
            QMessageBox.warning(self, "Error", "El codigo no puede estar vacio."); return
        if not self.txt_nombre.text().strip():
            QMessageBox.warning(self, "Error", "El nombre no puede estar vacio."); return
        if not self.txt_docente.text().strip():
            QMessageBox.warning(self, "Error", "El docente no puede estar vacio."); return
        self.accept()

    def get_datos(self) -> dict:
        return {
            "codigo":   self.txt_codigo.text().strip().upper(),
            "nombre":   self.txt_nombre.text().strip(),
            "docente":  self.txt_docente.text().strip(),
            "creditos": self.spn_cred.value(),
        }


class DialogMatricula(QDialog):

    def __init__(self, parent=None, controller=None):
        super().__init__(parent)
        self.c = controller
        self.setWindowTitle("Nueva Matricula")
        self.setMinimumWidth(430)
        self.setModal(True)

        lay = QVBoxLayout(self)
        lay.setSpacing(14)
        lay.setContentsMargins(24, 20, 24, 20)

        lbl = QLabel("Matricular Estudiante")
        lbl.setStyleSheet("font-size:16px; font-weight:bold; color:#1e2d40;")
        lay.addWidget(lbl)
        lay.addWidget(make_separator())

        form = QFormLayout()
        form.setSpacing(11)
        form.setLabelAlignment(Qt.AlignmentFlag.AlignRight)

        self.cmb_asig = QComboBox()
        for a in self.c.data.asignaturas:
            self.cmb_asig.addItem(f"{a.codigo}  -  {a.nombre}", a.codigo)
        self.cmb_asig.currentIndexChanged.connect(self._recargar_estudiantes)

        self.cmb_est = QComboBox()

        self.spn_nota = QDoubleSpinBox()
        self.spn_nota.setRange(0.0, 10.0)
        self.spn_nota.setSingleStep(0.1)
        self.spn_nota.setDecimals(2)
        self.spn_nota.setValue(0.0)

        form.addRow("Asignatura *",   self.cmb_asig)
        form.addRow("Estudiante *",   self.cmb_est)
        form.addRow("Nota (0-10) *",  self.spn_nota)
        lay.addLayout(form)

        self._recargar_estudiantes()

        lay.addWidget(make_separator())
        row = QHBoxLayout(); row.addStretch()
        btn_cancel = QPushButton("Cancelar"); btn_cancel.setObjectName("btn_secondary")
        btn_ok = QPushButton("Matricular"); btn_ok.setObjectName("btn_success")
        btn_cancel.clicked.connect(self.reject)
        btn_ok.clicked.connect(self._validar)
        row.addWidget(btn_cancel); row.addWidget(btn_ok)
        lay.addLayout(row)

    def _recargar_estudiantes(self):
        self.cmb_est.clear()
        if self.cmb_asig.count() == 0:
            return
        codigo = self.cmb_asig.currentData()
        for e in self.c.estudiantes_disponibles(codigo):
            self.cmb_est.addItem(f"{e.cedula}  -  {e.nombre}", e.cedula)

    def _validar(self):
        if self.cmb_asig.count() == 0:
            QMessageBox.warning(self, "Error", "No hay asignaturas disponibles."); return
        if self.cmb_est.count() == 0:
            QMessageBox.warning(self, "Error",
                "Todos los estudiantes ya estan matriculados en esta asignatura."); return
        self.accept()

    def get_datos(self) -> dict:
        return {
            "codigo": self.cmb_asig.currentData(),
            "cedula": self.cmb_est.currentData(),
            "nota":   self.spn_nota.value(),
        }


class DialogEditarNota(QDialog):

    def __init__(self, parent=None, controller=None):
        super().__init__(parent)
        self.c = controller
        self.setWindowTitle("Editar Nota")
        self.setMinimumWidth(430)
        self.setModal(True)

        lay = QVBoxLayout(self)
        lay.setSpacing(14)
        lay.setContentsMargins(24, 20, 24, 20)

        lbl = QLabel("Editar la nota de matricula")
        lbl.setStyleSheet("font-size:16px; font-weight:bold; color:#1e2d40;")
        lay.addWidget(lbl)
        lay.addWidget(make_separator())

        form = QFormLayout()
        form.setSpacing(11)
        form.setLabelAlignment(Qt.AlignmentFlag.AlignRight)

        self.cmb_est = QComboBox()
        for e in self.c.data.estudiantes:
            if any(m.estudiante.cedula == e.cedula for m in self.c.data.matriculas):
                self.cmb_est.addItem(f"{e.cedula}  -  {e.nombre}", e.cedula)
        self.cmb_est.currentIndexChanged.connect(self._recargar_materias)

        self.cmb_mat = QComboBox()
        self.cmb_mat.currentIndexChanged.connect(self._sincronizar_nota)

        self.spn_nota = QDoubleSpinBox()
        self.spn_nota.setRange(0.0, 10.0)
        self.spn_nota.setSingleStep(0.1)
        self.spn_nota.setDecimals(2)

        form.addRow("Estudiante *",  self.cmb_est)
        form.addRow("Materia *",     self.cmb_mat)
        form.addRow("Nueva nota *",  self.spn_nota)
        lay.addLayout(form)

        self._recargar_materias()

        lay.addWidget(make_separator())
        row = QHBoxLayout(); row.addStretch()
        btn_cancel = QPushButton("Cancelar"); btn_cancel.setObjectName("btn_secondary")
        btn_ok = QPushButton("Actualizar"); btn_ok.setObjectName("btn_warning")
        btn_cancel.clicked.connect(self.reject)
        btn_ok.clicked.connect(self.accept)
        row.addWidget(btn_cancel); row.addWidget(btn_ok)
        lay.addLayout(row)

    def _recargar_materias(self):
        self.cmb_mat.clear()
        if self.cmb_est.count() == 0:
            return
        cedula = self.cmb_est.currentData()
        for m in self.c.data.matriculas:
            if m.estudiante.cedula == cedula:
                self.cmb_mat.addItem(
                    f"{m.asignatura.codigo}  -  {m.asignatura.nombre}   (Nota actual: {m.nota:.2f})",
                    (cedula, m.asignatura.codigo)
                )
        self._sincronizar_nota()

    def _sincronizar_nota(self):
        key = self.cmb_mat.currentData()
        if not key:
            return
        cedula, codigo = key
        for m in self.c.data.matriculas:
            if m.estudiante.cedula == cedula and m.asignatura.codigo == codigo:
                self.spn_nota.setValue(m.nota)
                break

    def get_datos(self):
        key = self.cmb_mat.currentData()
        if key:
            return {"cedula": key[0], "codigo": key[1], "nota": self.spn_nota.value()}
        return None
