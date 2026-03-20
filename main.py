import sys
from PyQt6.QtWidgets import QApplication
from model.data_manager import DataManager
from controller.controller import Controller
from view.main_window import MainWindow
from utils.styles import APP_STYLE

app = QApplication(sys.argv)
app.setStyleSheet(APP_STYLE)

data = DataManager()
data.cargar()

controller = Controller(data)

win = MainWindow(controller)
win.show()

sys.exit(app.exec())
