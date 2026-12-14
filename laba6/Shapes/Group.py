from .Shape import Shape
from PyQt6.QtGui import QPainter, QColor, QPen, QBrush
from PyQt6.QtCore import QRect, Qt

class Group(Shape):
    def __init__(self):
        super().__init__(0,0)
        self._objects = []

    def add(self, obj):
        self._objects.append(obj)

    def get_objects(self):
        return self._objects.copy() #чтобы нельзя было менять извне

    def draw(self, painter):#рисовать все обьекты группы
        for obj in self._objects:
            obj.draw(painter)

        if self.is_selected():
            painter.save()
        
            color = Qt.GlobalColor.red
    
            painter.setPen(QPen(color, 2, Qt.PenStyle.DashLine))
            painter.setBrush(Qt.BrushStyle.NoBrush)
            painter.drawRect(self.get_rect())

            painter.restore()#востанавливает предыдушие настройки


    def contains(self, x, y):#нажали ли
        for obj in self._objects:
            if obj.contains(x, y):
                return True
        return False

    def get_rect(self):
        if not self._objects:
            return QRect()
        rect = self._objects[0].get_rect()

        for obj in self._objects[1:]:
            rect = rect.united(obj.get_rect())

        return rect
        
    def move(self, dx, dy, canvan_width, canvan_height):#переопределяем метод
        moved_box = self.get_rect().translated(dx, dy)
        if not self.check_bounds(moved_box,canvan_width, canvan_height):
            return False
        
        for obj in self._objects:
            obj.move(dx, dy, canvan_width, canvan_height)
        return True
    
    #False- проверяет и изменяет размер; True- только проверяет возможность
    def resize(self, dw, dh, canvan_width, canvan_height, check=False): 
        for obj in self._objects:
            if not obj.resize(dw, dh, canvan_width, canvan_height, True):
                return False
            
        if not check:
            for obj in self._objects:
                obj.resize(dw, dh, canvan_width, canvan_height)
        return True

        

    def set_color(self, color):
        for obj in self._objects:
            obj.set_color(color)
        

    def save(self):
        data = {
            "type": self.get_type(),
            "objects": []
        }

        for obj in self._objects:
            data["objects"].append(obj.save())
        return data

    def load(self, data, factory):
        self._objects.clear() #очищаем список объектов внутри группы

        for obj_data in data["objects"]: 
            obj = factory.create_shape(obj_data["type"])
            obj.load(obj_data, factory)
            self.add(obj)

    def set_selected(self, selected):
        super().set_selected(selected)

        for obj in self._objects:
            if isinstance(obj, Group):
                obj.set_selected(selected)


