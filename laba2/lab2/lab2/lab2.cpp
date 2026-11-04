#include <iostream>
#include <windows.h>

using namespace std;

class Shape {
private:
    int x, y;
protected:
    int like; //для примера. всегда инициализ. с нулем
public:
    Shape() : x(0), y(0), like(0) {
        cout << " Shape::Default constructor" << endl;
    }
    Shape(int x, int y) : x(x), y(y), like(0) {
        cout << "Constructor with parameters" << endl;
    }
    Shape(const Shape& s) : x(s.x), y(s.y), like(s.like) {
        cout << "Copy constructor" << endl;
    }

    ~Shape() {
        cout << "Destructor" << endl;
    }

    void draw() {
        cout << "Drawing shape" << endl;
    }
    void setCenter(int x, int y) {
        this->x = x;
        this->y = y;
    }
    void showCenter() const {
        cout << "Center: (" << x << ", " << y << ")" << endl;
    }
    int getX() const {
        return x;
    }
    int getY() const {
        return y;
    }
};

class Point : public Shape {
public:
    Point(int x, int y) : Shape(x, y) {
        cout << "Point constructor" << endl;
    }
    Point() : Shape() {
        cout << "Point default constructor" << endl;
    }
    Point(const Point& p) : Shape(p) {
        cout << "Point copy constructor" << endl;
    }
    ~Point() {
        cout << "Point destructor" << endl;
    }
    void Pluslike() {
        like++;
        cout << "Like: " << like << endl;
    }
    void draw() {
        Shape::draw();
        cout << "Point: (" << getX() << ", " << getY() << ")" << endl;
    }
    void showCenter() const {
        cout << "Point center: ";
        Shape::showCenter();
    }
};

class Square : public Shape {
private:
    int width = 1;
    int height = 2;
public:
    void draw() {
        cout << "Square: (" << getX() << ", " << getY() << ") - (" << width << ", " << height << ")" << endl;
    }
    void showCenter() const {
        cout << "Square center: ";
        Shape::showCenter();
    }
};

class Board {
private:
    Shape* s;
public:
    Board(const Shape& a) : s(new Shape(a)) {
        cout << "Board constructor" << endl;
    }
    Board(const Board& b) : s(new Shape(*b.s)) {
        cout << "Board copy constructor" << endl;
    }
    Board& operator=(const Board& b) {
        cout << "Board assignment operator" << endl;
        if (this != &b) {
            Shape* newS = new Shape(*b.s); //отдельная копия
            delete s;
            s = newS; //сохраняем адрес
        }
        return *this;//ссылку на обьект
    }

    ~Board() {
        delete s;
        cout << "Board destructor" << endl;
    }

};

class line {
private:
    Point p1;
    Point p2;
public:
    line(const Point& a, const Point& b) : p1(a), p2(b) { //передаем ссылку
        cout << "Line constructor" << endl;
    }
    void draw() {
        cout << "Line: (" << p1.getX() << ", " << p1.getY() << ") - (" << p2.getX() << ", " << p2.getY() << ")" << endl;
    }

    ~line() {
        cout << "Line destructor" << endl;
    }
};

class Triangle {// без конструктора копирования. глубокое копирование продемонстрировано в доске
private:
    Point* p1;//указатели
    Point* p2;
    Point* p3;
public:
    Triangle() : p1(new Point(0, 0)), p2(new Point(10, 0)), p3(new Point(5, 10)) {
        cout << "Triangle default constructor" << endl;
    }
    Triangle(const Triangle&) = delete;
    Triangle& operator=(const Triangle&) = delete;
    ~Triangle() {
        delete p1;
        delete p2;
        delete p3;
        cout << "Triangle destructor" << endl;
    }
};



int main() {
    SetConsoleOutputCP(CP_UTF8);
    // 
    // return 0;

    cout << "Constructors and destructors" << endl;
    {
        Shape s1;
        Shape s2(10, 20);
        Shape s3(s2);

        s1.showCenter();
        s2.showCenter();
        s3.showCenter();
    }
    cout << endl;
    {
        Point p1;
        Point p2(10, 20);
        Point p3(p2);
        p1.showCenter();
        p2.showCenter();
        p3.showCenter();
        p1.Pluslike();
        p1.Pluslike();
    }
    cout << endl;
    cout << "у потомка нет конструктора и деструктора" << endl;
    {
        Square r;
        r.draw();
        r.showCenter();
    }
    cout << endl;
    cout << "перекрытие невиртуальных методов" << endl;
    {
        Point p(10, 20);
        Shape* s = &p; //указатель 
        s->draw();
        p.draw();
    }
    cout << endl;
    cout << "срезка обьекта" << endl;
    {
        Point p(10, 20);
        Shape s = p;
        p.draw();
        s.draw();
    }
    cout << endl;
    cout << "присваивание обычных обьектов" << endl;
    {
        Point p1(10, 20);
        Point p2(30, 40);
        p1 = p2;
        p1.draw();
        p2.draw();
    }
    cout << endl;
    cout << "динамическое создание обьектов" << endl;
    {
        Shape* s1 = new Shape(10, 20);
        s1->showCenter();
        delete s1;
        Point* p = new Point(10, 20);
        p->showCenter();
        delete p;
    }
    cout << endl;
    cout << "копирование динамических обьектов" << endl;
    {
        Point* p1 = new Point(10, 20);
        Point* P2 = new Point(*p1);
        p1->showCenter();
        P2->showCenter();
        delete p1;
        delete P2;
    }
    cout << endl;
    cout << "копирование указателей" << endl;
    {
        Point* p1 = new Point(10, 20);
        Point* p2 = p1;
        p2->setCenter(30, 40);
        p1->showCenter();
        p2->showCenter();
        delete p1;
        p1 = nullptr;//зачем?
        p2 = nullptr;
    }
    cout << endl;
    cout << "указатель предка на потомка" << endl;
    {
        Point* p1 = new Point(10, 20);
        Shape* s = p1;
        p1->draw();
        s->draw();
        delete p1;
    }
    cout << endl;
    cout << "композиция по значению" << endl; {
        Point p1(0, 0);
        Point p2(10, 10);
        line l(p1, p2);
        l.draw();
    }
    cout << endl;
    cout << "композиция по указателю" << endl;
    {
        Triangle t;
    }
    cout << endl;
    cout << "конструктор глубого копирования" << endl;
    {
        Shape s1(10, 20);
        Board b(s1);
        Board b2(b);
    }
    cout << endl;
    cout << "оператор присваивания" << endl;
    {
        Shape s1(10, 20);
        Shape s2(30, 40);
        Board b1(s1);
        Board b2(s2);
        b1 = b2;
        b2 = b2;
    }
}