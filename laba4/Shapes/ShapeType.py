from .Circle import Circle
from .Ellipse import Ellipse
from .Rectangle import Rectangle
from .Triangle import Triangle

class ShapeType:
    @staticmethod
    def get_types():
        return [("Круг", Circle), ("Элипс", Ellipse), ("Квадрат", Rectangle), ("Треугольник", Triangle)]
        
