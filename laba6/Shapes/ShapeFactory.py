from .AbstractFactory import AbstractFactory
from .ShapeType import SHAPE_TYPES
from .Group import Group

class ShapeFactory(AbstractFactory):
    def create_shape(self, shape_type):
        if shape_type == "Group":
            return Group()
        for name, shape in SHAPE_TYPES:
            if shape.__name__ == shape_type:
                return shape(0,0)
        raise ValueError("Неизвестный тип объекта")