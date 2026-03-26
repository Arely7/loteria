import time
import random
from PyQt6.QtCore import QThread, pyqtSignal

class SubProceso(QThread):
    actualizar = pyqtSignal(int, int)

    def __init__(self, label, tiempo):
        super().__init__()
        self.label = label
        self.tiempo = tiempo

    def run(self):
        while True:
            num = random.randint(0, 7)
            print(num)
            #self.label.setText(num)
            self.actualizar.emit(num, num)
            time.sleep(self.tiempo)