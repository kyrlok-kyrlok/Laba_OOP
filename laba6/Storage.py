import json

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


    def save(self, path):
        data = {
            "count": self.get_len(),
            "objects": []
        }

        for obj in self._objects:
            data["objects"].append(obj.save())
        with open(path, "w", encoding="utf-8") as file:
                json.dump(data, file, indent=4, ensure_ascii=False)

    def load(self, path, factory):
        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)

        objects = []

        for obj_data in data["objects"]:
            obj = factory.create_shape(obj_data["type"])
            obj.load(obj_data, factory)
            objects.append(obj)
        self._objects = objects #чтобы при ошибке не потерять уже созданные фигуры
    
