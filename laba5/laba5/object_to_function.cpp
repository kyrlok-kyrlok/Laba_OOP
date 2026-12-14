#include <iostream>
#include <string>

using namespace std;

namespace {

class Base {
 public:

  Base() {
    cout << "Base()" << "\n";
  }

  Base(Base* obj) {
    cout << "Base(Base* obj)" << "\n";
  }

  Base(Base& obj) {
    cout << "Base(Base& obj)" << "\n";
  }

  virtual void print() const {
    cout << "Base class" << "\n";
  }

  virtual ~Base() {
    cout << "~Base()" << "\n";
  }
};

class Desc : public Base {
 public:

  Desc() {
    cout << "Desc()" << '\n';
  }

  Desc(Desc* obj) {
    cout << "Desc(Desc* obj)" << "\n";
  }

  Desc(Desc& obj) {
    cout << "Desc(Desc& obj)" << "\n";
  }

  void print() const override {
    cout << "Desc class" << "\n";
  }

  ~Desc() override {
    cout << "~Desc()" << "\n";
  }
};

void func1(Base  obj) {
  cout << "тело func1" << "\n";
  obj.print();
}

void func2(Base *obj) {
  cout << "тело func2" << "\n";
  obj->print();
}

void func3(Base &obj) {
  cout << "тело func3" << "\n";
  obj.print();
}

} // namespace

void runObjectToFunction() {
  cout << "Передача базового класса:" << "\n";
  Base base;

  cout << "\nВызов func1:" << "\n";
  func1(base);
  cout << "\nВызов func2:" << "\n";
  func2(&base);
  cout << "\nВызов func3:" << "\n";
  func3(base);

  cout << "\nПередача класса-наследника:" << "\n";
  Desc desc;

  cout << "\nВызов func1:" << "\n";   // Вызывается конструктор копирования базового класса.
  func1(desc);                        // Происходит срезка объекта
  cout << "\nВызов func2:" << "\n";
  func2(&desc);
  cout << "\nВызов func3:" << "\n";
  func3(desc);

  cout << "\nОсвобождаем память: " << "\n";
}
