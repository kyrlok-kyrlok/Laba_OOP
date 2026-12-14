#include <iostream>

using namespace std;

namespace {

class Base {
 public:

  Base() {
    cout << "Base()" << "\n";
  }

  virtual void virtualMethod() {
    cout << "Base virtualMethod()" << "\n";
  }

  void nonVirtualMethod() {
    cout << "Base nonVirtualMethod()" << "\n";
  }

  // Метод, вызывающий виртуальный метод.
  void method1_1() {
    cout << "Base method1(), вызывает virtualMethod()" << "\n";
    virtualMethod();
  }

  // Метод, вызывающий невиртуальный метод.
  void method1_2() {
    cout << "Base method2(), вызывает nonVirtualMethod() " << "\n";
    nonVirtualMethod();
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

  // Перекрытый вирт. метод
  void virtualMethod() override {
    cout << "Desc virtualMethod()" << "\n";
  }

  // Переопределённый метод
  void nonVirtualMethod() {
    cout << "Desc nonVirtualMethod()" << "\n";
  }

  ~Desc() override {
    cout << "~Desc" << "\n";
  }
};

void func(Base* obj) {
  obj->virtualMethod();
  obj->nonVirtualMethod();
}

} // namespace

void runVirtualMethod() {
  cout << "\nВызов методов у статических объектов:" << "\n";

  Base base;
  Desc desc;
  base.nonVirtualMethod();
  base.virtualMethod();
  desc.nonVirtualMethod();
  desc.virtualMethod();

  cout << "\nВызов методов через указатели на объект:" << "\n";

  Base* basePtr = new Base;
  Base* descPtr = new Desc;

  basePtr->nonVirtualMethod();
  basePtr->virtualMethod();
  descPtr->nonVirtualMethod();  // Вызывается метод базового класса
  descPtr->virtualMethod();

  cout << "\nВызов метода в методе у объекта класса-потомка:" << "\n";
  cout << "1) Статический объект:" << "\n";
  desc.method1_1();
  desc.method1_2();

  cout << "\n2) Указатель на объект:" << "\n";
  descPtr->method1_1();
  descPtr->method1_2();

  cout << "\nЗачем нужны виртуальные функции? " << "\n";
  func(basePtr);
  func(descPtr);                              

  cout << "\nОсвобождение памяти:" << "\n";
  delete basePtr;
  delete descPtr;
}
