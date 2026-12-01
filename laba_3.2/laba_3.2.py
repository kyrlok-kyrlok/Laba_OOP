import sys
from PyQt6.QtWidgets import QLineEdit, QLineEdit, QSplitter, QMenu, QGroupBox, QSpinBox, QSlider, QProgressBar, QListWidget, QRadioButton, QButtonGroup, QComboBox, QCheckBox, QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton
from PyQt6.QtCore import Qt, QObject, pyqtSignal, QSettings, QSignalBlocker


class Model(QObject):
    changed = pyqtSignal(int, int, int)

    def __init__(self):
        super().__init__()
        self.load()



    def get_a(self):
        return self._a
    def get_b(self):
        return self._b
    def get_c(self):
        return self._c

    def set_a(self, var):
        var = self.clamp(var)
        a, b, c = self._a, self._b, self._c

        if var > self._b:
            self._b = var
        if var > self._c:
            self._c = var
        self._a = var
        self.notify(a, b, c)
        

    def set_b(self, var):
        var = self.clamp(var)
        a, b, c = self._a, self._b, self._c

        self._b = max(self._a, min(var, self._c))

        self.notify(a, b, c)

    def set_c(self, var):
        var = self.clamp(var)
        a, b, c = self._a, self._b, self._c

        if var < self._b:
            self._b = var
        if var < self._a:
            self._a = var
        self._c = var
        self.notify(a, b, c)

    def save(self):
        settings = QSettings("UUST", "Lab3.2")
        settings.setValue("value_a", self._a)
        settings.setValue("value_b", self._b)
        settings.setValue("value_c", self._c)
        print("save")
    
    def load(self):
        settings = QSettings("UUST", "Lab3.2")
        self._a = settings.value("value_a", 10, type=int)
        self._b = settings.value("value_b", 20, type=int)
        self._c = settings.value("value_c", 30, type=int)
    
    def notify(self, a, b, c):
        if (a != self._a or b != self._b or c != self._c):
            print("Изменение!")
            self.changed.emit(self._a, self._b, self._c)

    def clamp(self, var):
        if var < 0:
            return 0
        elif var > 100:
            return 100
        return var




class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__() # инициализация родителя 
        self.setWindowTitle("Лаба 3.2")
        self.resize(900, 600)
        self.Model = Model()
        container = QWidget()                            
        self.setCentralWidget(container) # центральный виджет-контейнер
        roof = QHBoxLayout(container) # главный горизонталбный layout окна
        Acol = QGroupBox()
        Bcol = QGroupBox()
        Ccol = QGroupBox()
        Tcol = QGroupBox()

        self._AColumn = QVBoxLayout(Acol)
        self._BColumn = QVBoxLayout(Bcol)
        self._CColumn = QVBoxLayout(Ccol)
        self._TextColumn = QVBoxLayout(Tcol)

        roof.addWidget(Acol)
        roof.addWidget(Bcol)
        roof.addWidget(Ccol)
        roof.addWidget(Tcol)

        self._AText = QLineEdit()
        self._BText = QLineEdit()
        self._CText = QLineEdit()

        self._AColumn.addWidget(self._AText)
        self._BColumn.addWidget(self._BText)
        self._CColumn.addWidget(self._CText)

        self.ASpin = QSpinBox()
        self.BSpin = QSpinBox()
        self.CSpin = QSpinBox()

        self._AColumn.addWidget(self.ASpin)
        self._BColumn.addWidget(self.BSpin)
        self._CColumn.addWidget(self.CSpin)

        self.ASlider = QSlider(Qt.Orientation.Horizontal)
        self.BSlider = QSlider(Qt.Orientation.Horizontal)
        self.CSlider = QSlider(Qt.Orientation.Horizontal)

        self._AColumn.addWidget(self.ASlider)
        self._BColumn.addWidget(self.BSlider)
        self._CColumn.addWidget(self.CSlider)

        self._AColumn.addWidget(QLabel("Число A"))
        self._BColumn.addWidget(QLabel("Число B"))
        self._CColumn.addWidget(QLabel("Число C"))


        self.text = QLabel()
        self._TextColumn.addWidget(self.text)


        self._AText.editingFinished.connect(self.on_a_text)
        self._BText.editingFinished.connect(self.on_b_text)
        self._CText.editingFinished.connect(self.on_c_text)

        self.ASpin.editingFinished.connect(self.on_a_spin)
        self.BSpin.editingFinished.connect(self.on_b_spin)
        self.CSpin.editingFinished.connect(self.on_c_spin)

        self.ASlider.sliderReleased.connect(self.on_a_sLider)
        self.BSlider.sliderReleased.connect(self.on_b_sLider)
        self.CSlider.sliderReleased.connect(self.on_c_sLider)

        self.Model.changed.connect(self.otobraz)

        self.update_count = -1

        self.otobraz(self.Model.get_a(), self.Model.get_b(), self.Model.get_c())
     
    
    def otobraz(self, a, b, c):
        self.update_count += 1
        self._AText.setText(str(a))
        self._BText.setText(str(b))
        self._CText.setText(str(c))

        self.ASpin.setValue(a)
        self.BSpin.setValue(b)
        self.CSpin.setValue(c)

        self.ASlider.setValue(a)
        self.BSlider.setValue(b)
        self.CSlider.setValue(c)

        self.text.setText(f"A={a} <= B={b} <= C={c}\n количество обновленией={self.update_count}")


    def on_a_text(self):
        try:
            self.Model.set_a(int(self._AText.text()))
        except ValueError:
            pass
        self._AText.setText(str(self.Model.get_a()))

    def on_b_text(self):
        try:
            self.Model.set_b(int(self._BText.text()))
        except ValueError:
            pass
        self._BText.setText(str(self.Model.get_b()))

    def on_c_text(self):
        try:
            self.Model.set_c(int(self._CText.text()))
        except ValueError:
            pass
        self._CText.setText(str(self.Model.get_c()))

    def on_a_sLider(self):
        self.Model.set_a(self.ASlider.value())
        self.ASlider.setValue(self.Model.get_a())
    def on_b_sLider(self):
        self.Model.set_b(self.BSlider.value())
        self.BSlider.setValue(self.Model.get_b())
    def on_c_sLider(self):
        self.Model.set_c(self.CSlider.value())
        self.CSlider.setValue(self.Model.get_c())


    def on_a_spin(self):
        self.Model.set_a(self.ASpin.value())
        self.ASpin.setValue(self.Model.get_a())
    def on_b_spin(self):
        self.Model.set_b(self.BSpin.value())
        self.BSpin.setValue(self.Model.get_b())
    def on_c_spin(self):
        self.Model.set_c(self.CSpin.value())
        self.CSpin.setValue(self.Model.get_c())

    def closeEvent(self, event):
        self.Model.save()

if __name__ == "__main__":
    app = QApplication(sys.argv)          
    window = MainWindow()               
    window.show()                         
    sys.exit(app.exec()) # цикл обработки событий