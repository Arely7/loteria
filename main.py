import sys
from PyQt6 import QtWidgets, uic
from controller import SubProceso

class Ventana(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("./main.ui", self)
        self.btnHilo.clicked.connect(self.hilo)

        #DECLARAR HILOS
        self.hilo_1 = SubProceso(self.lbl_1, 1)
        self.hilo_2 = SubProceso(self.lbl_2, 0.25)
        self.hilo_3 = SubProceso(self.lbl_3, 0.5)
        self.hilo_4 = SubProceso(self.lbl_4, 2.25)
        self.hilo_5 = SubProceso(self.lbl_5, 1.25)

        self.hilo_1.actualizar.connect(self.actualizar_label)
        self.hilo_2.actualizar.connect(self.actualizar_label)

    def actualizar_label(self, num, num2):
        self.lbl_1.setText(str(num))
    def actualizar_label(self, num, num2):
        self.lbl_2.setText(str(num))

    def hilo(self):
        if self.btnHilo.text() == "INICIAR":
            print("Hilo Inicial")
            self.btnHilo.setStyleSheet("background-color: green")
            self.btnHilo.setText("DETENER")
            self.hilo_1.start()
            self.hilo_2.start()
            self.hilo_3.start()
            self.hilo_4.start()
            self.hilo_5.start()
        
app = QtWidgets.QApplication(sys.argv)
ventana = Ventana()
ventana.show()
sys.exit(app.exec())