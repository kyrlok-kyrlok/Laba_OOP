#include <iostream>
#include <memory>
#include <utility>
using namespace std;

namespace {

class Resource {
 private:
  int id;

 public:
  Resource(int id) : id(id) {
    cout << "Resource " << id << " создан" << "\n";
  }

  void Use() {
    cout << "Вызван метод объекта класса Resource, id: " << id << "\n";
  }

  ~Resource() {
    cout << "Resource " << id << " уничтожен" << "\n";
  }
};

void useUniquePtr(unique_ptr<Resource> ptr) {
  cout << "Используем unique_ptr в функции:" << "\n";
  ptr->Use();
} // ptr уничтожается здесь

void useSharedPtr(shared_ptr<Resource> ptr) {
  cout << "Используем shared_ptr в функции:" << "\n";
  ptr->Use();
  cout << "Счётчик use: " << ptr.use_count() << "\n";
} // Счетчик уменьшается

unique_ptr<Resource> createUnique() {
  auto ptr = make_unique<Resource>(100);
  ptr->Use();
  return ptr;
}

shared_ptr<Resource> createShared() {
  auto ptr = make_shared<Resource>(200);
  ptr->Use();
  return ptr;
}

} // namespace

void runSmartPointer() {
  cout << "\nИспользование unique_ptr:" << "\n";

  auto unique1 = unique_ptr<Resource>(new Resource(1)); // Можно также через make_unique
  unique1->Use();

  // auto unique2 = unique1;              // Ошибка - нельзя копировать
  auto unique2 = move(unique1);           // Можно перемещать(передавать владение)
  unique2->Use();
  // unique1->Use();                      // Ошибка - unique1 пустой

  unique2.swap(unique1);                  // Метод swap для передачи владения
  unique1->Use();
  // unique2->Use();                      // Ошибка - unique2 пустой

  useUniquePtr(move(unique1));            // Должны перемещать, иначе - ошибка.

  auto unique3 = createUnique();
  unique3->Use();

  cout << "\nИспользование shared_ptr:" << "\n";

  auto shared1 = make_shared<Resource>(2);  
  shared1->Use();
  cout << "Счётчик use: " << shared1.use_count() << "\n";

  shared_ptr<Resource> shared2 = shared1;   // Можно копировать, всё ок
  shared1->Use();
  shared2->Use();
  cout << "Счётчик use: " << shared2.use_count() << "\n";     // Счётчик увеличился

  useSharedPtr(shared1);
  cout << "Счётчик use: " << shared2.use_count() << "\n";

  auto shared3 = createShared();
  shared3->Use();

  // При выходе из зоны видимости умные указатели автоматически освобождают память

  cout << "\nИспользование сырых указателей: " << "\n";

  Resource* raw1 = new Resource(3);
  raw1->Use();

  Resource* raw2;
  raw2 = raw1;
  delete raw1;
  // raw2->Use();                        // Ошибка - обращение к удалённой памяти

  Resource* raw3 = new Resource(4);
  delete raw3;                          // Без delete будет утечка памяти. Неудобно

  cout << "\nОсвобождение памяти умными указателями: " << "\n";
}
