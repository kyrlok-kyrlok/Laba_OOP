from .Shape import Shape
from PyQt6.QtGui import QPainter, QColor, QPen, QBrush
from PyQt6.QtCore import QRect

class Circle(Shape):
    min_size = 20
    def __init__(self, x, y):
        super().__init__(x, y)
        self._radius = 50

    def contains(self, x, y): # bool
        dx = x - self._x
        dy = y - self._y

        return dx**2 + dy**2 <= self._radius**2

    def draw(self, painter):
        self.setup_paiter(painter)
        painter.drawEllipse(self._x - self._radius, self._y - self._radius, self._radius*2, self._radius*2)

    def get_rect(self):
        return QRect(
            self._x - self._radius,
            self._y - self._radius,
            2* self._radius,
            2* self._radius
        )

    def resize(self, dw, dh, canvan_width, canvan_height, check=False):
        new_radius = self._radius + dw
        if new_radius <= self.min_size:
            return False 

        new_box = QRect(
            self._x - new_radius,
            self._y - new_radius,
            2* new_radius,
            2* new_radius
        )

        if self.check_bounds(new_box, canvan_width, canvan_height):
            if not check:
                self._radius = new_radius
            return True
        return False

    def save(self):
        data = super().save()
        data["radius"] = self._radius
        return data

    def load(self, data, factory):
        super().load(data, factory)
        self._radius = data["radius"]