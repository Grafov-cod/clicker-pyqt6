import sys
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QApplication,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


def load_stylesheet(path: str) -> str:
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        print(f"Файл {path} не найден, запускаю без стилей")
        return ""


class Clicker(QWidget):
    def __init__(self):
        super().__init__()
        self.count = 0

        # Настройки окна
        self.setWindowTitle("Кликер на PyQt6")
        self.setFixedSize(340, 320)

        # Главный компоновщик
        self.main_layout = QVBoxLayout()
        self.main_layout.setSpacing(20)
        self.main_layout.setContentsMargins(25, 25, 25, 25)

        # Заголовок 
        self.title_label = QLabel("Кликер")
        self.title_label.setObjectName("titleLabel")
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Метка-счётчик
        self.counter_label = QLabel("0")
        self.counter_label.setObjectName("counter")
        self.counter_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Компоновщик для кнопок
        self.buttons_layout = QHBoxLayout()
        self.buttons_layout.setSpacing(15)

        # Кнопка «Клик»
        self.click_btn = QPushButton("Клик!")
        self.click_btn.setObjectName("clickBtn")
        self.click_btn.setFixedHeight(55)
        self.click_btn.clicked.connect(self.on_click)

        # Кнопка «Сброс»
        self.reset_btn = QPushButton("Сброс")
        self.reset_btn.setObjectName("resetBtn")
        self.reset_btn.setFixedHeight(55)
        self.reset_btn.clicked.connect(self.on_reset)

        # Сборка интерфейса
        self.buttons_layout.addWidget(self.click_btn)
        self.buttons_layout.addWidget(self.reset_btn)

        self.main_layout.addWidget(self.title_label)
        self.main_layout.addWidget(self.counter_label)
        self.main_layout.addLayout(self.buttons_layout)

        self.setLayout(self.main_layout)

    def on_click(self):
        self.count += 1
        self.counter_label.setText(str(self.count))
        self.update_counter_style()

    def on_reset(self):
        self.count = 0
        self.counter_label.setText("0")
        self.update_counter_style()

    def update_counter_style(self):
        if self.count >= 10:
            self.counter_label.setProperty("milestone", True)
        else:
            self.counter_label.setProperty("milestone", False)
        
        # Применение стилей
        self.counter_label.style().unpolish(self.counter_label)
        self.counter_label.style().polish(self.counter_label)



app = QApplication(sys.argv)

qss = load_stylesheet("PyQT_work\project3\style.qss")
app.setStyleSheet(qss)

window = Clicker()
window.show()
sys.exit(app.exec())
