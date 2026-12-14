from abc import ABC, abstractclassmethod

class AbstractFactory(ABC):
    @abstractclassmethod
    def create_shape(self, shape_type):
        pass