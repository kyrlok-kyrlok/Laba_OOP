



import sys
from PyQt6.QtWidgets import QLineEdit, QSplitter, QMenu , QSpinBox, QSlider, QProgressBar, QListWidget, QRadioButton, QButtonGroup, QComboBox, QCheckBox, QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton
from PyQt6.QtCore import Qt, QTimer 
from PyQt6.QtGui import QPainter, QColor, QPen, QBrush
import math

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()                           # инициализация родителя 
        self.setWindowTitle("Лаба 3.1")

        self.resize(900, 600)
        self._storage = MyStorage()

    def paintEvent(self, event):
        painter = QPainter(self)

        for i in range(self._storage.get_len()):
            self._storage.get_object(i).draw(painter)
            
    def mousePressEvent(self, event):  
        if event.button() == Qt.MouseButton.LeftButton:
            pos = event.position().toPoint()
            for i in range(self._storage.get_len()):
                obj = self._storage.get_object(i)
                if obj.contains(pos.x(), pos.y()):
                    if obj.is_selected():
                        obj.set_selected(False)
                    else:
                        obj.set_selected(True)
                    break
            else: 
                circle = CCircle(pos.x(), pos.y(), 50)
                self._storage.add(circle)
            self.update()

    def keyPressEvent(self, event):
        if event.key() == Qt.Key.Key_Backspace:
            for i in range(self._storage.get_len() - 1, -1, -1):
                if self._storage.get_object(i).is_selected():
                    self._storage.remove(i)
            self.update()



class CCircle:
    def __init__(self, x, y, radius):
        self._x = x
        self._y = y 
        self._selected = False # выделенное состояние
        self._radius = radius

    def is_selected(self): # гетер
        return self._selected
    def set_selected(self, selected):
        self._selected = selected

    def contains(self, x, y): # bool
        dx = x - self._x
        dy = y - self._y

        return dx**2 + dy**2 <= self._radius**2

    def draw(self, painter):
        if self._selected:
            pen = QPen(QColor("red"), 3)
        else: 
            pen = QPen(QColor("black"), 1)
        painter.setBrush(QBrush(QColor("blue")))
        painter.setPen(pen)
        painter.drawEllipse(self._x - self._radius, self._y - self._radius, self._radius*2, self._radius*2)

class MyStorage:
    def __init__(self):
        self._objects = []
    
    def add(self, obj):
        self._objects.append(obj)

    def get_object(self, index):
        return self._objects[index]

    def get_len(self):
        return len(self._objects)

    def remove(self, index):
        self._objects.pop(index)

    

if __name__ == "__main__":
    app = QApplication(sys.argv)          
    window = MainWindow()               
    window.show()                         
    sys.exit(app.exec()) # цикл обработки событий