#include <iostream>
#include <memory>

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

// Локальные объекты с автоматическим временем жизни
Base func1() {
  Base local;
  return local;
}

// В func2 и func3 указатель и ссылка становятся висячими после выхода из функции

/*
Base* func2() {
  Base local;
  return &local;
}

Base& func3() {
  Base local;
  return local;
}
*/

// Динамические объекты
Base func4() {
  Base* dynamic = new Base();
  return dynamic;        // Утечка памяти т.к не удаляем память в куче
}

Base* func5() {
  Base* dynamic = new Base();
  return dynamic;
}

Base& func6() {
  Base* dynamic = new Base();
  return *dynamic;            // Вызывающая сторона должна освободить объект
}

} // namespace

void runObjectFromFunction() {
  cout << "\nЛокальные объекты:" << "\n";

  cout << "func1" << "\n";
  Base res1 = func1();
  res1.print();

  cout << "\nfunc2: указатель на локальный объект становится висячим\n";
  cout << "\nfunc3: ссылка на локальный объект становится висячей\n";

  cout << "\nДинамические объекты:" << "\n";

  cout << "func4" << "\n";
  Base res4 = func4();
  res4.print();

  cout << "\nfunc5" << "\n";
  Base* res5 = func5();
  res5->print();
  delete res5;

  cout << "\nfunc6" << "\n";
  Base& res6 = func6();
  res6.print();
  delete &res6;                // Получаем адрес объекта, созданного через new в func6

  cout << "\nУничтожение объектов, возвращённых по значению:\n";
}
