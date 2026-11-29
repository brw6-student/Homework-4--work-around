import sys
import random

from PySide6.QtWidgets import (
    QMainWindow, 
    QWidget, 
    QVBoxLayout,
    QLabel,
    QPushButton,
    QApplication,
)

from PySide6.QtCore import Qt, QSize

#the Class
class Counter (QMainWindow):
    def __init__(Self):
        super().__init__()

        #The cool window
        Self.setWindowTitle("Counter App")
        Self.setFixedSize(QSize(200,300))

        #Number start of counter
        Self.counter = 0

        #Central widget
        central_widget = QWidget()
        Self.setCentralWidget(central_widget)

        #The Layout
        layout = QVBoxLayout()

    #The Counter display
        Self.label = QLabel ("counter; 0")
        Self.label.setAlignment(Qt.AlignCenter)
        layout.addWidget(Self.label)

    #increase button
        Self.increase_button = QPushButton("increase")
        Self.increase_button.clicked.connect(Self.increase_counter)
        layout.addWidget(Self.increase_button)

    #decrease button
        Self.decrease_button = QPushButton("decrease")
        Self.decrease_button.clicked.connect(Self.decrease_counter)
        layout.addWidget(Self.decrease_button)

    #Reset button
        Self.reset_button = QPushButton("reset")
        Self.reset_button.clicked.connect(Self.reset_counter)
        layout.addWidget(Self.reset_button)

        central_widget.setLayout(layout)

    #random button(extracredit)
        Self.random_button = QPushButton("random")
        Self.random_button.clicked.connect(Self.random_counter)
        layout.addWidget(Self.random_button)

#Increasing/Decreasing&Reseting the counter
    def increase_counter(self):
        self.counter += 1
        self.update_display()

    def decrease_counter(self):
        self.counter -= 1
        self.update_display()

    def reset_counter(self):
        self.counter = 0
        self.update_display()

    def update_display(self):
        self.label.setText(f"Counter: {self.counter}")

    #Random counter (extra credit)- the math 
    def random_counter(self):
        self.counter = random.randint(-10, 10)
        self.update_display()

#Run
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Counter()
    window.show()
    sys.exit(app.exec())