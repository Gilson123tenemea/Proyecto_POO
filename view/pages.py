from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QLineEdit, QTableWidgetItem, QMessageBox, QDialog,
    QGroupBox, QRadioButton, QCheckBox, QComboBox, QTextEdit
)
from PyQt6.QtGui import QColor
from PyQt6.QtCore import Qt
from utils.constants import PERIODO, NOTA_MINIMA_APROBACION
from utils.styles import make_separator, make_table
from view.dialogs import (
    DialogEstudiante, DialogAsignatura, DialogMatricula, DialogEditarNota
)


# =====================================================================
# Pagina: Estudiantes
# =====================================================================

class EstudiantesPage(QWidget):

    def __init__(self, controller):
        super().__init__()
        self.c = controller
        self._build()

    def _build(self):
        lay = QVBoxLayout(self)
        lay.setContentsMargins(24, 20, 24, 20)
        lay.setSpacing(14)

        # Header
        hdr = QHBoxLayout()
        col = QVBoxLayout()
        t = QLabel("Estudiantes"); t.setObjectName("page_title")
        s = QLabel(f"Gestion de estudiantes  ·  Periodo {PERIODO[0]}-{PERIODO[1]}")
        s.setObjectName("page_subtitle")
        col.addWidget(t); col.addWidget(s)
        hdr.addLayout(col); hdr.addStretch()
        btn_nuevo = QPushButton("+ Nuevo"); btn_nuevo.setObjectName("btn_success")
        btn_nuevo.clicked.connect(self._registrar)
        hdr.addWidget(btn_nuevo)
        lay.addLayout(hdr)

        # Barra de busqueda y acciones
        bar = QHBoxLayout()
        self.txt_buscar = QLineEdit()
        self.txt_buscar.setPlaceholderText("Buscar por cedula o nombre...")
        self.txt_buscar.textChanged.connect(lambda _: self._filtrar())
        btn_editar   = QPushButton("Editar");   btn_editar.setObjectName("btn_warning")
        btn_editar.clicked.connect(self._editar)
        btn_eliminar = QPushButton("Eliminar"); btn_eliminar.setObjectName("btn_danger")
        btn_eliminar.clicked.connect(self._eliminar)
        bar.addWidget(self.txt_buscar); bar.addWidget(btn_editar); bar.addWidget(btn_eliminar)
        lay.addLayout(bar)

        # Tabla
        self.tabla = make_table(["Cedula", "Nombre", "Edad", "Carrera", "Email"])
        lay.addWidget(self.tabla)

        self.lbl_count = QLabel()
        self.lbl_count.setStyleSheet("color:#7f8fa4; font-size:12px;")
        lay.addWidget(self.lbl_count)

        self.refresh()

    def refresh(self):
        self._cargar(self.c.data.estudiantes)

    def _cargar(self, lista):
        self.tabla.setRowCount(0)
        for e in lista:
            r = self.tabla.rowCount(); self.tabla.insertRow(r)
            self.tabla.setItem(r, 0, QTableWidgetItem(e.cedula))
            self.tabla.setItem(r, 1, QTableWidgetItem(e.nombre))
            self.tabla.setItem(r, 2, QTableWidgetItem(str(e.edad)))
            self.tabla.setItem(r, 3, QTableWidgetItem(e.carrera))
            self.tabla.setItem(r, 4, QTableWidgetItem(e.email))
        self.lbl_count.setText(f"{len(lista)} estudiante(s)")

    def _filtrar(self):
        t = self.txt_buscar.text().lower().strip()
        self._cargar(
            [e for e in self.c.data.estudiantes
             if t in e.cedula.lower() or t in e.nombre.lower()]
            if t else self.c.data.estudiantes
        )

    def _registrar(self):
        dlg = DialogEstudiante(self, carreras=self.c.data.carreras)
        if dlg.exec() != QDialog.DialogCode.Accepted:
            return
        d = dlg.get_datos()
        ok, msg = self.c.registrar_estudiante(
            d["cedula"], d["nombre"], d["edad"], d["carrera"], d["email"]
        )
        if ok:
            self.refresh()
            QMessageBox.information(self, "Exito", msg)
        else:
            QMessageBox.warning(self, "Error", msg)

    def _editar(self):
        row = self.tabla.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Atencion", "Seleccione un estudiante de la tabla.")
            return
        cedula = self.tabla.item(row, 0).text()
        e = self.c._dic_estudiantes().get(cedula)
        if not e:
            return
        dlg = DialogEstudiante(self, estudiante=e, carreras=self.c.data.carreras)
        if dlg.exec() != QDialog.DialogCode.Accepted:
            return
        d = dlg.get_datos()
        ok, msg = self.c.editar_estudiante(
            d["cedula"], d["nombre"], d["edad"], d["carrera"], d["email"]
        )
        if ok:
            self.refresh()
            QMessageBox.information(self, "Exito", msg)
        else:
            QMessageBox.warning(self, "Error", msg)

    def _eliminar(self):
        row = self.tabla.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Atencion", "Seleccione un estudiante de la tabla.")
            return
        cedula = self.tabla.item(row, 0).text()
        nombre = self.tabla.item(row, 1).text()

        mats_rel = sum(1 for m in self.c.data.matriculas if m.estudiante.cedula == cedula)
        msg = f"Eliminar a '{nombre}'?"
        if mats_rel:
            msg += f"\n\nSe eliminaran tambien {mats_rel} matricula(s) asociada(s)."
        if QMessageBox.question(
            self, "Confirmar", msg,
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        ) != QMessageBox.StandardButton.Yes:
            return

        ok, msg, _ = self.c.eliminar_estudiante(cedula)
        if ok:
            self.refresh()
            QMessageBox.information(self, "Exito", msg)
        else:
            QMessageBox.warning(self, "Error", msg)


# =====================================================================
# Pagina: Asignaturas
# =====================================================================

class AsignaturasPage(QWidget):

    def __init__(self, controller):
        super().__init__()
        self.c = controller
        self._build()

    def _build(self):
        lay = QVBoxLayout(self)
        lay.setContentsMargins(24, 20, 24, 20)
        lay.setSpacing(14)

        hdr = QHBoxLayout()
        col = QVBoxLayout()
        t = QLabel("Asignaturas"); t.setObjectName("page_title")
        s = QLabel("Gestion de materias y docentes"); s.setObjectName("page_subtitle")
        col.addWidget(t); col.addWidget(s)
        hdr.addLayout(col); hdr.addStretch()
        btn_nueva = QPushButton("+ Nueva"); btn_nueva.setObjectName("btn_success")
        btn_nueva.clicked.connect(self._registrar)
        hdr.addWidget(btn_nueva)
        lay.addLayout(hdr)

        bar = QHBoxLayout()
        self.txt_buscar = QLineEdit()
        self.txt_buscar.setPlaceholderText("Buscar por codigo o nombre...")
        self.txt_buscar.textChanged.connect(lambda _: self._filtrar())
        btn_eliminar = QPushButton("Eliminar"); btn_eliminar.setObjectName("btn_danger")
        btn_eliminar.clicked.connect(self._eliminar)
        bar.addWidget(self.txt_buscar); bar.addWidget(btn_eliminar)
        lay.addLayout(bar)

        self.tabla = make_table(["Codigo", "Nombre", "Docente", "Creditos"])
        lay.addWidget(self.tabla)

        self.lbl_count = QLabel()
        self.lbl_count.setStyleSheet("color:#7f8fa4; font-size:12px;")
        lay.addWidget(self.lbl_count)

        self.refresh()

    def refresh(self):
        self._cargar(self.c.data.asignaturas)

    def _cargar(self, lista):
        self.tabla.setRowCount(0)
        for a in lista:
            r = self.tabla.rowCount(); self.tabla.insertRow(r)
            self.tabla.setItem(r, 0, QTableWidgetItem(a.codigo))
            self.tabla.setItem(r, 1, QTableWidgetItem(a.nombre))
            self.tabla.setItem(r, 2, QTableWidgetItem(a.docente))
            c = QTableWidgetItem(str(a.creditos))
            c.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            self.tabla.setItem(r, 3, c)
        self.lbl_count.setText(f"{len(lista)} asignatura(s)")

    def _filtrar(self):
        t = self.txt_buscar.text().lower().strip()
        self._cargar(
            [a for a in self.c.data.asignaturas
             if t in a.codigo.lower() or t in a.nombre.lower()]
            if t else self.c.data.asignaturas
        )

    def _registrar(self):
        dlg = DialogAsignatura(self)
        if dlg.exec() != QDialog.DialogCode.Accepted:
            return
        d = dlg.get_datos()
        ok, msg = self.c.registrar_asignatura(
            d["codigo"], d["nombre"], d["docente"], d["creditos"]
        )
        if ok:
            self.refresh()
            QMessageBox.information(self, "Exito", msg)
        else:
            QMessageBox.warning(self, "Error", msg)

    def _eliminar(self):
        row = self.tabla.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Atencion", "Seleccione una asignatura de la tabla.")
            return
        codigo = self.tabla.item(row, 0).text()
        nombre = self.tabla.item(row, 1).text()

        mats_rel = sum(1 for m in self.c.data.matriculas if m.asignatura.codigo == codigo)
        msg = f"Eliminar la asignatura '{nombre}'?"
        if mats_rel:
            msg += f"\n\nSe eliminaran tambien {mats_rel} matricula(s) asociada(s)."
        if QMessageBox.question(
            self, "Confirmar", msg,
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        ) != QMessageBox.StandardButton.Yes:
            return

        ok, msg, _ = self.c.eliminar_asignatura(codigo)
        if ok:
            self.refresh()
            QMessageBox.information(self, "Exito", msg)
        else:
            QMessageBox.warning(self, "Error", msg)


# =====================================================================
# Pagina: Matriculas
# =====================================================================

class MatriculasPage(QWidget):

    def __init__(self, controller):
        super().__init__()
        self.c = controller
        self._build()

    def _build(self):
        lay = QVBoxLayout(self)
        lay.setContentsMargins(24, 20, 24, 20)
        lay.setSpacing(14)

        hdr = QHBoxLayout()
        col = QVBoxLayout()
        t = QLabel("Matriculas"); t.setObjectName("page_title")
        s = QLabel("Registro de estudiantes en asignaturas"); s.setObjectName("page_subtitle")
        col.addWidget(t); col.addWidget(s)
        hdr.addLayout(col); hdr.addStretch()
        btn_mat = QPushButton("+ Matricular"); btn_mat.setObjectName("btn_success")
        btn_mat.clicked.connect(self._matricular)
        hdr.addWidget(btn_mat)
        lay.addLayout(hdr)

        bar = QHBoxLayout()
        self.txt_buscar = QLineEdit()
        self.txt_buscar.setPlaceholderText("Buscar por estudiante o asignatura...")
        self.txt_buscar.textChanged.connect(lambda _: self._filtrar())

        # Filtro por estado con QRadioButton
        grp = QGroupBox("Estado")
        grp.setFixedHeight(55)
        grp_lay = QHBoxLayout(grp); grp_lay.setContentsMargins(8, 2, 8, 2)
        self.rb_todos      = QRadioButton("Todos");     self.rb_todos.setChecked(True)
        self.rb_aprobados  = QRadioButton("Aprobados")
        self.rb_reprobados = QRadioButton("Reprobados")
        for rb in (self.rb_todos, self.rb_aprobados, self.rb_reprobados):
            rb.toggled.connect(lambda _: self._filtrar())
            grp_lay.addWidget(rb)

        btn_nota = QPushButton("Editar Nota"); btn_nota.setObjectName("btn_warning")
        btn_nota.clicked.connect(self._editar_nota)

        bar.addWidget(self.txt_buscar); bar.addWidget(grp); bar.addWidget(btn_nota)
        lay.addLayout(bar)

        self.tabla = make_table(["Estudiante", "Asignatura", "Nota", "Estado"])
        lay.addWidget(self.tabla)

        self.lbl_count = QLabel()
        self.lbl_count.setStyleSheet("color:#7f8fa4; font-size:12px;")
        lay.addWidget(self.lbl_count)

        self.refresh()

    def refresh(self):
        self._cargar(self.c.data.matriculas)

    def _cargar(self, lista):
        self.tabla.setRowCount(0)
        for m in lista:
            r = self.tabla.rowCount(); self.tabla.insertRow(r)
            self.tabla.setItem(r, 0, QTableWidgetItem(m.estudiante.nombre))
            self.tabla.setItem(r, 1, QTableWidgetItem(m.asignatura.nombre))

            nota_item = QTableWidgetItem(f"{m.nota:.2f}")
            nota_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            self.tabla.setItem(r, 2, nota_item)

            estado_item = QTableWidgetItem(m.estado())
            estado_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            if m.estado() == "Aprobado":
                estado_item.setForeground(QColor("#1e8449"))
                estado_item.setBackground(QColor("#d5f5e3"))
            else:
                estado_item.setForeground(QColor("#a93226"))
                estado_item.setBackground(QColor("#fadbd8"))
            self.tabla.setItem(r, 3, estado_item)

        self.lbl_count.setText(f"{len(lista)} matricula(s)")

    def _lista_filtrada(self):
        t = self.txt_buscar.text().lower().strip()
        lista = self.c.data.matriculas
        if t:
            lista = [m for m in lista
                     if t in m.estudiante.nombre.lower() or t in m.asignatura.nombre.lower()]
        if self.rb_aprobados.isChecked():
            lista = [m for m in lista if m.nota >= NOTA_MINIMA_APROBACION]
        elif self.rb_reprobados.isChecked():
            lista = [m for m in lista if m.nota < NOTA_MINIMA_APROBACION]
        return lista

    def _filtrar(self):
        self._cargar(self._lista_filtrada())

    def _matricular(self):
        if not self.c.data.asignaturas:
            QMessageBox.warning(self, "Error", "No hay asignaturas registradas."); return
        if not self.c.data.estudiantes:
            QMessageBox.warning(self, "Error", "No hay estudiantes registrados."); return
        dlg = DialogMatricula(self, controller=self.c)
        if dlg.exec() != QDialog.DialogCode.Accepted:
            return
        d = dlg.get_datos()
        ok, msg = self.c.registrar_matricula(d["cedula"], d["codigo"], d["nota"])
        if ok:
            self.refresh()
            QMessageBox.information(self, "Exito", msg)
        else:
            QMessageBox.warning(self, "Error", msg)

    def _editar_nota(self):
        if not self.c.data.matriculas:
            QMessageBox.warning(self, "Error", "No hay matriculas registradas."); return
        dlg = DialogEditarNota(self, controller=self.c)
        if dlg.exec() != QDialog.DialogCode.Accepted:
            return
        d = dlg.get_datos()
        if not d:
            return
        ok, msg = self.c.editar_nota(d["cedula"], d["codigo"], d["nota"])
        if ok:
            self.refresh()
            QMessageBox.information(self, "Exito", msg)
        else:
            QMessageBox.warning(self, "Error", msg)


# =====================================================================
# Pagina: Reportes
# =====================================================================

class ReportesPage(QWidget):

    def __init__(self, controller):
        super().__init__()
        self.c = controller
        self._build()

    def _build(self):
        lay = QVBoxLayout(self)
        lay.setContentsMargins(24, 20, 24, 20)
        lay.setSpacing(14)

        t = QLabel("Reportes y Estadisticas"); t.setObjectName("page_title")
        s = QLabel("Analisis del rendimiento academico"); s.setObjectName("page_subtitle")
        lay.addWidget(t); lay.addWidget(s)

        btn_row = QHBoxLayout()
        for label, slot in [
            ("Promedio por Estudiante", self._rep_promedio),
            ("Aprobados / Reprobados",  self._rep_estados),
            ("Ranking Estudiantil",     self._rep_ranking),
            ("Estadisticas Generales",  self._rep_estadisticas),
        ]:
            btn = QPushButton(label)
            btn.clicked.connect(slot)
            btn_row.addWidget(btn)
        lay.addLayout(btn_row)

        opts = QHBoxLayout()

        # QComboBox para seleccionar estudiante en reporte de promedio
        lbl_e = QLabel("Estudiante:")
        self.cmb_est = QComboBox()
        self.cmb_est.setMinimumWidth(250)
        self._poblar_combo_est()

        # QCheckBox para incluir promedio ponderado
        self.chk_ponderado = QCheckBox("Incluir promedio ponderado por creditos")
        self.chk_ponderado.setChecked(True)

        opts.addWidget(lbl_e); opts.addWidget(self.cmb_est)
        opts.addSpacing(20); opts.addWidget(self.chk_ponderado)
        opts.addStretch()
        lay.addLayout(opts)
        lay.addWidget(make_separator())

        self.output = QTextEdit()
        self.output.setReadOnly(True)
        self.output.setPlaceholderText("Seleccione un reporte para visualizarlo aqui.")
        lay.addWidget(self.output)

    def refresh(self):
        self._poblar_combo_est()

    def _poblar_combo_est(self):
        self.cmb_est.clear()
        self.cmb_est.addItem("-- Seleccione un estudiante --", None)
        for e in self.c.data.estudiantes:
            self.cmb_est.addItem(f"{e.cedula}  -  {e.nombre}", e.cedula)

    def _rep_promedio(self):
        cedula = self.cmb_est.currentData()
        if not cedula:
            QMessageBox.warning(self, "Atencion", "Seleccione un estudiante del desplegable.")
            return
        texto = self.c.reporte_promedio(cedula, self.chk_ponderado.isChecked())
        self.output.setPlainText(texto)

    def _rep_estados(self):
        self.output.setPlainText(self.c.reporte_estados())

    def _rep_ranking(self):
        self.output.setPlainText(self.c.reporte_ranking())

    def _rep_estadisticas(self):
        self.output.setPlainText(self.c.reporte_estadisticas())
