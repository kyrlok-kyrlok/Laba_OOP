from abc import ABC, abstractclassmethod
from PyQt6.QtGui import QPainter, QColor, QPen, QBrush
from PyQt6.QtCore import QRect, Qt

class Shape(ABC): # абстрактный класс
    selected_color = Qt.GlobalColor.red
    def __init__(self, x, y):
        self._x = x
        self._y = y 
        self._selected = False # выделенное состояние
        self.border_color = QColor(0,0,0)
        self.border_width = 2 
        self.color = QColor(255, 0, 0)
    
    @abstractclassmethod
    def draw(self, painter):
        pass

    @abstractclassmethod
    def contains(self, x, y):
        pass

    @abstractclassmethod
    def get_rect(self):
        pass

    @abstractclassmethod
    def resize(self, dw, dh, canvan_width, canvan_height, check=False):
        pass


    def setup_paiter(self, painter): #цвета
        if self._selected:
            pen = QPen(QColor(self.border_color), 3)
        else: 
            pen = QPen(QColor(self.selected_color), 1)
        painter.setBrush(QBrush(QColor(self.color)))
        painter.setPen(pen)

       

    def move(self, dx, dy, canvan_width, canvan_height):
        moved_box = self.get_rect().translated(dx, dy)
        if not self.check_bounds(moved_box,canvan_width, canvan_height):
            return False
        self._x += dx
        self._y += dy
        return True

        
    def check_bounds(self, box, canvan_width, canvan_height): #выход за границу рабочей области
        return (box.left() >= 4 and box.right() +5 <= canvan_width and box.top() >= 4 and box.bottom() +5 <= canvan_height)

    def set_color(self, color):
        self.color = color

    def is_selected(self): # гетер
        return self._selected
    def set_selected(self, selected):
        self._selected = selected
    def get_position(self):
        return self._x, self._y
    def set_position(self, x, y):
        self._x = x
        self._y = y

    def get_type(self):
        return type(self).__name__
    
    def save(self):
        return{
            "type": self.get_type(),
            "x": self._x,
            "y": self._y,
            "color": self.color.name()
        }

    def load(self, data, factory):
        self._x = data["x"]
        self._y = data["y"]
        self.color = QColor(data["color"])
