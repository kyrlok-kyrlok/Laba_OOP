#include <iostream>

#ifdef _WIN32
#include <windows.h>
#endif

void runObjectToFunction();
void runObjectFromFunction();
void runVirtualMethod();
void runTypeChecking();
void runSmartPointer();

int main() {
#ifdef _WIN32
  SetConsoleOutputCP(CP_UTF8);
#endif

  std::cout << "=== Передача объектов в функции (object_to_function.cpp) ===\n";
  runObjectToFunction();

  std::cout << "\n=== Возврат объектов из функций (object_from_function.cpp) ===\n";
  runObjectFromFunction();

  std::cout << "\n=== Виртуальные методы (virtual_method.cpp) ===\n";
  runVirtualMethod();

  std::cout << "\n=== Проверка типов (Type_checking.cpp) ===\n";
  runTypeChecking();

  std::cout << "\n=== Умные указатели (smart_pointer.cpp) ===\n";
  runSmartPointer();
}
