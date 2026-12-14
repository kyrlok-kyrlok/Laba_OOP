#include <iostream>
#include <string>

using namespace std;

namespace {

class Base {
 public:
  string baseData = "baseData";

  Base() {
    cout << "Base()" << "\n";
  }

  virtual string classname() const {
    return "Base";
  }

  virtual bool isA(const string& className) const {
    return className == "Base";
  }

  void baseMethod() {
    cout << "baseMethod" << "\n";
  }

  virtual ~Base() {
    cout << "~Base()" << "\n";
  }
};

class Desc : public Base {
 public:
  string descData = "descData";

  Desc() {
    cout << "Desc()" << '\n';
  }

  string classname() const override {
    return "Desc";
  }

  bool isA(const string& className) const override {
    return (className == "Desc") || Base::isA(className);
  }

  void descMethod() {
    cout << "descMethod" << "\n";
  }

  ~Desc() override {
    cout << "~Desc" << "\n";
  }
};

void demonstrateDangers() {
  cout << "static_cast<Desc*>(&base) при объекте Base даёт неопределённое поведение\n";
  cout << "Приведение адреса int к Desc* не создаёт объект Desc. Вызов метода недопустим\n";
/*
  Base base;

  cout << "Преообразовываем адрес базового объекта к указателю на класс-наследник" << "\n";
  Desc* dangerousCast = static_cast<Desc*>(&base);

  cout << "Проверяем доступ к полям класса:" << "\n";
  cout << dangerousCast->baseData << "\n";
  // cout << dangerousCast->descData << "\n";  Ошибка!

  cout << "Изменение полей класса:" << "\n";
  dangerousCast->baseData = "upd_baseData"; // Приведение выше уже привело к неопределённому поведению
  cout << dangerousCast->baseData << "\n";

  // Изменение данных: записываем в случайную память(ошибка)
  // dangerousCast->descData = "upd_descData";
  // cout << dangerousCast->descData << "\n";

  cout << "Проверка вызова методов классов:" << "\n";
  dangerousCast->baseMethod();
  dangerousCast->descMethod();                          // Работает, но не должно. Undefined Behavior
  cout << dangerousCast->classname() << "\n";

  cout << "Кастуем адрес объекта типа int к указателю на объект класса Desc" << "\n";
  int num = 42;
  Desc* intCast = (Desc*)&num;
  intCast->descMethod();                 // Работает, но не должно. Undefined Behavior
  // cout << intCast->descData << "\n";  ОШИБКА!
  // intCast->~Desc();                   ОШИБКА!
*/
}

void demonstrateSafe(Base* obj) {
  Desc* safeCast = dynamic_cast<Desc*>(obj);

  if (safeCast) {
    cout << "Успешное преобразование" << "\n";
    safeCast->descMethod();
  } else {
    cout << "Неуспешное преобразование (safeCast == nullptr)" << "\n";
  }

  cout << "Ручная проверка:" << "\n";
  if (obj->isA("Desc")) {
    Desc* safeCast = static_cast<Desc*>(obj);
    cout << "Успешное преобразование" << "\n";
    safeCast->descMethod();
  } else {
    cout << "Неуспешное преобразование" << "\n";
  }

}

} // namespace

void runTypeChecking() {
  cout << "Опасное приведение типов:" << "\n";
  demonstrateDangers();

  cout << "\nБезопасное приведение типов:" << "\n";
  Base base;
  demonstrateSafe(&base);

  cout << "\n";

  Desc desc;
  demonstrateSafe(&desc);

  cout << "\nОсвобождаем память: " << "\n";
}
