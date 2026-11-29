import sys
from PySide6.QtWidgets import (
    QApplication,
    QComboBox,
    QLabel,
    QMainWindow,
    QPushButton,
    QWidget,
    QVBoxLayout,
    QLineEdit,
)
from PySide6.QtCore import Qt

class TemperatureConverter(QMainWindow):
    def __init__(self):
        super().__init__()

        #The main window 
        self.setWindowTitle("Temperature Converter")
        self.setFixedSize(400, 300)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        layout = QVBoxLayout()
        central_widget.setLayout(layout)
        #Temperature input
        self.enter_label = QLabel("Enter Temperature:")
        layout.addWidget(self.enter_label)

        self.temperature_input = QLineEdit()
        self.temperature_input.setPlaceholderText("E.g 28 or -40")
        layout.addWidget(self.temperature_input)

        #conversion stuff
        self.conversion_combo = QComboBox()
        self.conversion_combo.addItems(["Celsius to Fahrenheit", "Fahrenheit to Celsius"])
        layout.addWidget(self.conversion_combo)

        self.convert_button = QPushButton("Convert")
        self.convert_button.clicked.connect(self.convert_temperature)
        layout.addWidget(self.convert_button)

        #Result display
        self.result_label = QLabel("Result:")
        self.result_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.result_label)

    #math time
    def convert_temperature(self):
        raw_temperature = self.temperature_input.text().strip()

        try:
            temperature = float(raw_temperature)
        except ValueError:
            self.result_label.setText("Result: Invalid input")
            return

        conversion_type = self.conversion_combo.currentText()
        if conversion_type == "Celsius to Fahrenheit":
            converted_temperature = (temperature * 9/5) + 32
        else:
            self.result_label.setText("Result: Invalid conversion type")
            return
            converted_temperature = (temperature - 32) * 5/9    
        self.result_label.setText(f"Result: {converted_temperature}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = TemperatureConverter()
    window.show()
    sys.exit(app.exec())