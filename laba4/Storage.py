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
