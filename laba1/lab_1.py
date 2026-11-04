import sys
from PyQt6.QtWidgets import QLineEdit, QSplitter, QMenu , QSpinBox, QSlider, QProgressBar, QListWidget, QRadioButton, QButtonGroup, QComboBox, QCheckBox, QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton
from PyQt6.QtCore import Qt, QTimer 
from PyQt6.QtGui import QPainter, QColor 
import math

class MainWindow(QMainWindow):                      
    def __init__(self):
        super().__init__()                           # инициализация родителя 
        self.setWindowTitle("Лаба 1")

        self.dynamic_btns = []                       # список ссылок на динамически созданные кнопки, чтобы Python не удалил их сборщиком мусора

        self.setMouseTracking(True)

        self.resize(900, 600)
        cont = QWidget()                            
        self.setCentralWidget(cont)                  # центральный виджет-контейнер

        roof = QVBoxLayout(cont)                     # главный вертикальный layout окна
        self.Mainlabel = QLabel("text")              # сюда пишем реакции на сигналы
        self.Reactionlabel = QLabel("text")
        roof.addWidget(self.Mainlabel)
        roof.addWidget(self.Reactionlabel)
        self.maincolumns = QSplitter(Qt.Orientation.Horizontal)         
        roof.addWidget(self.maincolumns)  
        self.downcolumns = QHBoxLayout()             # горизонтальный layout
        roof.addLayout(self.downcolumns)   

        self.Down_Button = QPushButton("Сбросить все")
        self.Down_Button.clicked.connect(self.reset)  # сигнал clicked 
        self.downcolumns.addWidget(self.Down_Button)

        #left
        self.left = QWidget()
        self.left_columns = QVBoxLayout(self.left)            # вертикальный layout
        self.left_label = QLabel("text_left")
        self.left_columns.addWidget(self.left_label)
       
        self.Left_Button = QPushButton("Left_Button")
        self.Left_Button.clicked.connect(self.on_any_button)  # сигнал clicked 
        self.left_columns.addWidget(self.Left_Button)

        self.left_combo = QComboBox()                        # выпадающий список
        self.left_combo.addItems(["Обычная", "Красная", "Синяя"])
        self.left_columns.addWidget(self.left_combo)
        self.left_combo.currentIndexChanged.connect(self.on_theme_changed)  # смена пункта 
        
        self.left_list = QListWidget()                       # список выбора
        self.left_list.addItems(["Первый", "Второй", "Третий", "Четвёртый"])
        self.left_columns.addWidget(self.left_list)

        self.left_list.currentRowChanged.connect(self.on_list_changed)  # смена строки
        self.left_columns.addStretch()                      

        #mid
        self.mid = QWidget()
        self.mid_columns = QVBoxLayout(self.mid)                     # средняя колонка — вертикальный layout
        self.mid_label = QLabel("text_mid")
        self.mid_columns.addWidget(self.mid_label)
        
        self.mid_Button = QPushButton("mid_Button")
        self.mid_Button.clicked.connect(self.on_any_button) 
        self.mid_columns.addWidget(self.mid_Button)
        
        self.mid_input = QLineEdit()                         # поле ввода
        self.mid_input.setPlaceholderText("введи текст")
        self.mid_columns.addWidget(self.mid_input)
        self.mid_input.textChanged.connect(self.on_text_changed)   # сигнал 
        
        self.mid_slider = QSlider(Qt.Orientation.Horizontal)       # горизонтальный слайдер
        self.mid_slider.setRange(0, 100)
        self.mid_slider.setValue(0)
        self.mid_columns.addWidget(self.mid_slider)

        self.mid_progress = QProgressBar()                         # шкала прогресса
        self.mid_progress.setRange(0, 100)
        self.mid_progress.setValue(0)                             # стартовое значение как у слайдера
        self.mid_columns.addWidget(self.mid_progress)
        self.mid_slider.valueChanged.connect(self.on_slider_changed)  

        self.mid_spin = QSpinBox()                                 # числовое поле со стрелками
        self.mid_spin.setRange(0, 100)
        self.mid_spin.setValue(0)
        self.mid_columns.addWidget(self.mid_spin)

        self.mid_spin.valueChanged.connect(self.mid_slider.setValue)#сигнал одного виджета подключён напрямую к слоту другого. при равном значении сигнал не испускается
        self.mid_slider.valueChanged.connect(self.mid_spin.setValue)
        self.mid_columns.addStretch()                             

        #right
        self.right = QWidget()
        self.right_columns = QVBoxLayout(self.right)                        
        self.right_label = QLabel("text_right")
        self.right_columns.addWidget(self.right_label)
        
        self.right_Button = QPushButton("right_Button")
        self.right_Button.clicked.connect(self.on_any_button)
        self.right_columns.addWidget(self.right_Button)
        
        self.right_check = QCheckBox("Включить левую кнопку")
        self.right_check.setChecked(True)
        self.right_columns.addWidget(self.right_check)
        self.right_check.stateChanged.connect(self.on_check_changed)   # чекбокс
        
        self.right_radio1 = QRadioButton("Вариант А")
        self.right_radio2 = QRadioButton("Вариант Б")
        self.right_radio3 = QRadioButton("Вариант В")

        self.radio_group = QButtonGroup(self)   # группа живет вместе с окном
        self.radio_group.addButton(self.right_radio1, 1)   
        self.radio_group.addButton(self.right_radio2, 2)   
        self.radio_group.addButton(self.right_radio3, 3)   
        self.right_radio1.setChecked(True)   # выбор по умолчанию

        self.right_columns.addWidget(self.right_radio1)
        self.right_columns.addWidget(self.right_radio2)
        self.right_columns.addWidget(self.right_radio3)
        self.radio_group.idToggled.connect(self.on_radio_toggled)   # слот
        
        self.paint_area = PaintWidget()                             # свой виджет с paintEvent
        self.paint_area.setMinimumHeight(150)
        self.right_columns.addWidget(self.paint_area)
                       
        self.right_labeltime = QLabel("часы")
        self.right_columns.addWidget(self.right_labeltime)
        self.timer = QTimer(self)                                   # таймер
        self.timer.timeout.connect(self.on_tick)                    # сигнал timeout
        self.timer.start(1000)   # 1 секунда
        self.tick_count = 0
        

        self.right_columns.addStretch()                             # прижать всё к верху
        
        
        self.maincolumns.addWidget(self.left)             
        self.maincolumns.addWidget(self.mid)
        self.maincolumns.addWidget(self.right)

        self.Left_Button.click()   # программно на левую кнопку при запуске



        # Меню Файл
        file_menu = self.menuBar().addMenu("Файл")
        act_exit = file_menu.addAction("Выход")
        act_exit.triggered.connect(self.close)                      # слот close

        # Меню Действия
        actions_menu = self.menuBar().addMenu("Действия")
        act_click = actions_menu.addAction("Программно нажать левую кнопку")
        act_click.triggered.connect(self.Left_Button.click)         # программный вызов сигнала click
        act_click.setShortcut("Ctrl+L")

        # Меню Справка
        help_menu = self.menuBar().addMenu("Справка")
        act_about = help_menu.addAction("О программе")
        act_about.triggered.connect(self.on_about)                  # слот

        


    def on_any_button(self): # сигнал clicked 
        btn = self.sender() 
        self.Mainlabel.setText(f"Нажато: {btn.text()}")
        if btn is self.Left_Button:                                
            self.right_label.setText("Левая нажата" )
        elif btn is self.mid_Button:
            self.mid_label.setText("Средняя нажата")
        elif btn is self.right_Button:
            self.left_label.setText("Правая нажата")
    
    def on_text_changed(self, text):                                 # приходит от сигнала
        self.Mainlabel.setText(f"Ввод: {text}")

    def on_check_changed(self, state):
        # 0 — не отмечен, 2 — отмечен (особенности Qt6)
        enabled = state == 2
        self.Left_Button.setEnabled(enabled)                         # меняем свойство другого объекта

    def on_theme_changed(self, idx):
        themes = {
            0: "background-color: white; color: black;",
            1: "background-color: lightcoral; color: black;",
            2: "background-color: lightblue; color: black;",
        }
        self.Mainlabel.setStyleSheet(themes[idx])                    # runtime-изменение стиля
    
    def on_radio_toggled(self, id, checked):
        if checked:   # нам нужно только True
            self.Mainlabel.setText(f"Переключено на id={id}")
    
    def on_list_changed(self, row):                                  # row от сигнала
        if row >= 0:                                                 
            item = self.left_list.item(row).text()
            self.Mainlabel.setText(f"Выбран пункт: {item}")

    def on_slider_changed(self, value):                              # одно событие - два объекта
        self.mid_progress.setValue(value)
        self.Mainlabel.setText(f"Слайдер: {value}")

    def on_about(self):
        self.Mainlabel.setText("Лаба 1.")

    def on_tick(self):
        self.tick_count += 1
        self.right_labeltime.setText(f"Тик: {self.tick_count}")
        self.paint_area.set_angle((self.tick_count * 10) % 360)      # меняем угол

    def mousePressEvent(self, event):                                # событие мыши
        if event.button() == Qt.MouseButton.LeftButton:
            btn = QPushButton(f"btn{len(self.dynamic_btns)}", self) 
            pos = event.position().toPoint()
            btn.move(pos)                                            # позиционируем вне layout
            btn.resize(80, 30)
            btn.clicked.connect(self.on_dynamic_clicked)
            btn.show()                                               
            self.dynamic_btns.append(btn)                            # сохраняем ссылку от GC
            self.Mainlabel.setText(f"Создано кнопок: {len(self.dynamic_btns)}")

    def on_dynamic_clicked(self):
        btn = self.sender()                                          # какая из динамических нажата
        self.Mainlabel.setText(f"Удаляю {btn.text()}")
        self.dynamic_btns.remove(btn)
        btn.deleteLater()   

    def reset(self):   
        self.Mainlabel.setText("text")
        self.left_label.setText("text_left")
        self.mid_label.setText("text_mid")
        self.right_label.setText("text_right")
    
        self.mid_input.clear()

        self.left_list.clearSelection()
        self.left_combo.setCurrentIndex(0)

        self.mid_slider.setValue(0)
        self.mid_spin.setValue(0)
        self.mid_progress.setValue(0)

        self.right_check.setChecked(True)
        self.right_radio1.setChecked(True)

        self.tick_count = 0

        self.paint_area.set_angle(0)

        for btn in self.dynamic_btns:
            btn.deleteLater()
        self.dynamic_btns.clear() 

        self.maincolumns.setSizes([300, 300, 300])
        


    def mouseReleaseEvent(self, event):
        self.Reactionlabel.setText("Мышь отпущена")

    def mouseMoveEvent(self, event):
        pos = event.position().toPoint()
        self.setWindowTitle(f"Мышь: {pos.x()}x{pos.y()}")

    def keyPressEvent(self, event):
        self.Reactionlabel.setText(f"Клавиша нажата: {event.text() or event.key()}")
        if event.key() == Qt.Key.Key_Escape:
            self.close()

    def keyReleaseEvent(self, event):
        self.Reactionlabel.setText(f"Клавиша отпущена: {event.text() or event.key()}")

    def resizeEvent(self, event):
        self.setWindowTitle(f"Размер: {self.width()} x {self.height()}")
        super().resizeEvent(event)


class PaintWidget(QWidget):                                          # рисует в paintEvent
    def __init__(self):
        super().__init__()                                           
        self.angle = 0                                               

    def set_angle(self, a):
        self.angle = a
        self.update()   # Qt вызовет paintEvet (перересовка)

    def paintEvent(self, event):                                     # переопределение события рисования
        painter = QPainter(self)                                   
        painter.fillRect(self.rect(), QColor("white"))# фон
        painter.setBrush(QColor("tomato"))  # круг
        painter.drawEllipse(20, 20, 80, 80)
        painter.drawText(120, 60, f"Угол: {self.angle}")
        # линия от центра под углом
        cx, cy, r = 60, 60, 40
        x = cx + r * math.cos(math.radians(self.angle))              # координаты конца линии
        y = cy + r * math.sin(math.radians(self.angle))
        painter.drawLine(cx, cy, int(x), int(y))
   

if __name__ == "__main__":
    app = QApplication(sys.argv)          
    window = MainWindow()               
    window.show()                         
    sys.exit(app.exec())# цикл обработки событий