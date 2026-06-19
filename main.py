import sys

from PyQt6 import QtCore, QtGui, QtWidgets

from core.basic import BasicCalculator
from core.converter import NumberConverter
from core.currency import CurrencyConverter
from core.network import NetworkCalculator


class ProCalculatorGUI(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Pro Calculator System")
        self.resize(820, 620)

        self.tabs = QtWidgets.QTabWidget()
        self.setCentralWidget(self.tabs)

        self.tabs.addTab(self.create_calculator_tab(), "Calculator")
        self.tabs.addTab(self.create_converter_tab(), "Number Converter")
        self.tabs.addTab(self.create_currency_tab(), "Currency Converter")
        self.tabs.addTab(self.create_network_tab(), "Networking Tools")
        self.tabs.addTab(self.create_programmer_tab(), "Programmer Mode")

        self.status = self.statusBar()
        self.status.showMessage("Ready")
        self.last_calc_answer = ""

        self.setStyleSheet("""
            QMainWindow {
                background-color: #171717;
            }
            QTabWidget::pane {
                border: 1px solid #444;
                background: #1e1e1e;
            }
            QTabBar::tab {
                background: #2b2b2b;
                color: #dcdcdc;
                padding: 10px 18px;
                border: 1px solid #444;
                border-bottom: none;
                border-top-left-radius: 6px;
                border-top-right-radius: 6px;
                min-width: 120px;
            }
            QTabBar::tab:selected {
                background: #3d3d3d;
                color: #ffffff;
            }
            QWidget {
                color: #e8e8e8;
                background: #1e1e1e;
                font-family: Segoe UI, Arial, sans-serif;
            }
            QLabel, QGroupBox {
                color: #f0f0f0;
            }
            QLineEdit, QComboBox, QTextEdit {
                background: #242424;
                border: 1px solid #555;
                border-radius: 5px;
                color: #f2f2f2;
                padding: 8px;
            }
            QPushButton {
                background-color: #3c3c3c;
                border: 1px solid #5c5c5c;
                border-radius: 6px;
                color: #f0f0f0;
                padding: 10px 14px;
            }
            QPushButton:hover {
                background-color: #515151;
            }
            QPushButton:pressed {
                background-color: #2f2f2f;
            }
            QGroupBox {
                border: 1px solid #444;
                border-radius: 6px;
                margin-top: 12px;
                padding: 12px;
            }
            QGroupBox:title {
                subcontrol-origin: margin;
                left: 12px;
                padding: 0 4px;
            }
        """)

    def create_calculator_tab(self):
        widget = QtWidgets.QWidget()
        main_layout = QtWidgets.QHBoxLayout(widget)

        left_panel = QtWidgets.QVBoxLayout()
        form = QtWidgets.QFormLayout()

        self.calc_input_a = QtWidgets.QLineEdit()
        self.calc_input_b = QtWidgets.QLineEdit()
        self.calc_input_a.setPlaceholderText("Enter first number")
        self.calc_input_b.setPlaceholderText("Enter second number")
        self.calc_input_a.setFocusPolicy(QtCore.Qt.FocusPolicy.ClickFocus)
        self.calc_input_b.setFocusPolicy(QtCore.Qt.FocusPolicy.ClickFocus)

        self.calc_operation = QtWidgets.QComboBox()
        self.calc_operation.addItems([
            "Add",
            "Subtract",
            "Multiply",
            "Divide",
            "Square Root",
            "Power",
            "Factorial",
        ])

        form.addRow("Number A:", self.calc_input_a)
        form.addRow("Number B:", self.calc_input_b)
        form.addRow("Operation:", self.calc_operation)

        self.calc_result = QtWidgets.QLabel("Result will appear here")
        self.calc_result.setWordWrap(True)
        self.calc_result.setMinimumHeight(48)
        self.calc_result.setStyleSheet("font-weight: bold; font-size: 14px;")

        button = QtWidgets.QPushButton("Calculate")
        button.clicked.connect(self.calculate_basic)

        target_group = QtWidgets.QGroupBox("Numeric input target")
        target_layout = QtWidgets.QHBoxLayout(target_group)
        self.target_a = QtWidgets.QRadioButton("A")
        self.target_b = QtWidgets.QRadioButton("B")
        self.target_a.setChecked(True)
        target_layout.addWidget(self.target_a)
        target_layout.addWidget(self.target_b)

        self.active_calc_field = self.calc_input_a
        self.target_a.toggled.connect(lambda checked: self.set_active_calc_field(self.calc_input_a if checked else self.calc_input_b))
        self.calc_input_a.focused = lambda: self.set_active_calc_field(self.calc_input_a)
        self.calc_input_b.focused = lambda: self.set_active_calc_field(self.calc_input_b)
        self.calc_input_a.installEventFilter(self)
        self.calc_input_b.installEventFilter(self)

        left_panel.addLayout(form)
        left_panel.addWidget(target_group)
        left_panel.addWidget(button)
        left_panel.addWidget(self.calc_result)
        left_panel.addStretch()

        keypad_group = QtWidgets.QGroupBox("Calculator Keypad")
        keypad_layout = QtWidgets.QGridLayout(keypad_group)
        keypad_buttons = [
            ("7", 0, 0), ("8", 0, 1), ("9", 0, 2), ("C", 0, 3),
            ("4", 1, 0), ("5", 1, 1), ("6", 1, 2), ("⌫", 1, 3),
            ("1", 2, 0), ("2", 2, 1), ("3", 2, 2), ("+/-", 2, 3),
            ("0", 3, 0), (".", 3, 1), ("00", 3, 2), ("Ans", 3, 3),
        ]

        for text, row, col in keypad_buttons:
            btn = QtWidgets.QPushButton(text)
            btn.setMinimumSize(64, 52)
            btn.clicked.connect(lambda _, t=text: self.press_keypad_button(t))
            keypad_layout.addWidget(btn, row, col)

        main_layout.addLayout(left_panel, 3)
        main_layout.addWidget(keypad_group, 2)

        return widget

    def create_converter_tab(self):
        widget = QtWidgets.QWidget()
        layout = QtWidgets.QVBoxLayout(widget)

        form = QtWidgets.QFormLayout()
        self.converter_input = QtWidgets.QLineEdit()
        self.converter_input.setPlaceholderText("Enter a numeric value")

        self.converter_from = QtWidgets.QComboBox()
        self.converter_from.addItems(["2", "8", "10", "16"])

        self.converter_to = QtWidgets.QComboBox()
        self.converter_to.addItems(["2", "8", "10", "16"])

        form.addRow("Value:", self.converter_input)
        form.addRow("From Base:", self.converter_from)
        form.addRow("To Base:", self.converter_to)

        self.converter_result = QtWidgets.QLabel("Result will appear here")
        self.converter_result.setWordWrap(True)
        self.converter_result.setMinimumHeight(40)

        button = QtWidgets.QPushButton("Convert")
        button.clicked.connect(self.convert_number)

        layout.addLayout(form)
        layout.addWidget(button)
        layout.addWidget(self.converter_result)
        layout.addStretch()

        return widget

    def create_currency_tab(self):
        widget = QtWidgets.QWidget()
        layout = QtWidgets.QVBoxLayout(widget)

        form = QtWidgets.QFormLayout()
        self.currency_amount = QtWidgets.QLineEdit()
        self.currency_amount.setPlaceholderText("Enter amount")

        self.currency_from = QtWidgets.QComboBox()
        self.currency_from.addItems(["USD", "EUR", "GBP", "JPY", "INR", "KSH"])

        self.currency_to = QtWidgets.QComboBox()
        self.currency_to.addItems(["USD", "EUR", "GBP", "JPY", "INR", "KSH"])

        form.addRow("Amount:", self.currency_amount)
        form.addRow("From:", self.currency_from)
        form.addRow("To:", self.currency_to)

        self.currency_result = QtWidgets.QLabel("Result will appear here")
        self.currency_result.setWordWrap(True)
        self.currency_result.setMinimumHeight(40)

        button = QtWidgets.QPushButton("Convert")
        button.clicked.connect(self.convert_currency)

        layout.addLayout(form)
        layout.addWidget(button)
        layout.addWidget(self.currency_result)
        layout.addStretch()

        return widget

    def create_network_tab(self):
        widget = QtWidgets.QWidget()
        layout = QtWidgets.QVBoxLayout(widget)

        self.network_input = QtWidgets.QLineEdit()
        self.network_input.setPlaceholderText("192.168.1.0/24")

        button = QtWidgets.QPushButton("Inspect Network")
        button.clicked.connect(self.calculate_network)

        self.network_output = QtWidgets.QTextEdit()
        self.network_output.setReadOnly(True)
        self.network_output.setMinimumHeight(200)

        layout.addWidget(QtWidgets.QLabel("Network CIDR or IPv4 address:"))
        layout.addWidget(self.network_input)
        layout.addWidget(button)
        layout.addWidget(self.network_output)
        layout.addStretch()

        return widget

    def create_programmer_tab(self):
        widget = QtWidgets.QWidget()
        layout = QtWidgets.QVBoxLayout(widget)

        form = QtWidgets.QFormLayout()
        int_validator = QtGui.QIntValidator(-2147483648, 2147483647)

        self.programmer_value_a = QtWidgets.QLineEdit()
        self.programmer_value_a.setValidator(int_validator)
        self.programmer_value_a.setPlaceholderText("Enter integer A")

        self.programmer_value_b = QtWidgets.QLineEdit()
        self.programmer_value_b.setValidator(int_validator)
        self.programmer_value_b.setPlaceholderText("Enter integer B (optional)")

        self.programmer_bitop = QtWidgets.QComboBox()
        self.programmer_bitop.addItems(["AND", "OR", "XOR"])

        form.addRow("Integer A:", self.programmer_value_a)
        form.addRow("Integer B:", self.programmer_value_b)
        form.addRow("Bitwise Operator:", self.programmer_bitop)

        display_layout = QtWidgets.QFormLayout()
        self.programmer_binary = QtWidgets.QLabel("-")
        self.programmer_octal = QtWidgets.QLabel("-")
        self.programmer_hex = QtWidgets.QLabel("-")
        self.programmer_bitwise = QtWidgets.QLabel("-")

        display_layout.addRow("Binary:", self.programmer_binary)
        display_layout.addRow("Octal:", self.programmer_octal)
        display_layout.addRow("Hex:", self.programmer_hex)
        display_layout.addRow("Bitwise Result:", self.programmer_bitwise)

        self.programmer_value_a.textChanged.connect(self.update_programmer_outputs)
        self.programmer_value_b.textChanged.connect(self.update_programmer_outputs)
        self.programmer_bitop.currentTextChanged.connect(self.update_programmer_outputs)

        layout.addLayout(form)
        layout.addSpacing(12)
        layout.addLayout(display_layout)
        layout.addStretch()

        return widget

    def calculate_basic(self):
        try:
            operation = self.calc_operation.currentText()

            if operation in ("Square Root", "Factorial"):
                a = self.parse_float(self.calc_input_a)
            else:
                a = self.parse_float(self.calc_input_a)
                b = self.parse_float(self.calc_input_b)

            if operation == "Add":
                result = BasicCalculator.add(a, b)
            elif operation == "Subtract":
                result = BasicCalculator.subtract(a, b)
            elif operation == "Multiply":
                result = BasicCalculator.multiply(a, b)
            elif operation == "Divide":
                result = BasicCalculator.divide(a, b)
            elif operation == "Square Root":
                result = BasicCalculator.square_root(a)
            elif operation == "Power":
                result = BasicCalculator.power(a, b)
            elif operation == "Factorial":
                integer_value = int(a)
                if integer_value != a or integer_value < 0:
                    raise ValueError("Factorial requires a non-negative integer")
                result = BasicCalculator.factorial(integer_value)
            else:
                raise ValueError("Unsupported operation")

            self.last_calc_answer = result
            self.calc_result.setText(f"Result: {result}")
            self.status.showMessage("Calculation completed", 5000)
        except Exception as exc:
            self.show_error(str(exc))

    def convert_number(self):
        try:
            value = self.converter_input.text().strip()
            if not value:
                raise ValueError("Enter a value to convert")

            from_base = int(self.converter_from.currentText())
            to_base = int(self.converter_to.currentText())
            result = NumberConverter.convert(value, from_base, to_base)
            self.converter_result.setText(f"Result: {result}")
            self.status.showMessage("Number conversion completed", 5000)
        except Exception as exc:
            self.show_error(str(exc))

    def convert_currency(self):
        try:
            amount = self.parse_float(self.currency_amount)
            from_currency = self.currency_from.currentText()
            to_currency = self.currency_to.currentText()
            result = CurrencyConverter.convert(amount, from_currency, to_currency)
            self.currency_result.setText(f"{amount} {from_currency} = {result:.4f} {to_currency}")
            self.status.showMessage("Currency conversion completed", 5000)
        except Exception as exc:
            self.show_error(str(exc))

    def calculate_network(self):
        try:
            network_value = self.network_input.text().strip()
            if not network_value:
                raise ValueError("Enter a CIDR network or IPv4 address")

            info = NetworkCalculator.subnet_information(network_value)
            binary_network = NetworkCalculator.ip_to_binary(info["network_address"])

            output_lines = [
                f"Network Address: {info['network_address']}",
                f"Broadcast Address: {info['broadcast_address']}",
                f"Subnet Mask: {info['subnet_mask']}",
                f"Hostmask: {info['hostmask']}",
                f"Total Hosts: {info['total_hosts']}",
                f"Usable Hosts: {info['usable_hosts']}",
                f"Network Address (Binary): {binary_network}",
            ]

            self.network_output.setPlainText("\n".join(output_lines))
            self.status.showMessage("Network inspection completed", 5000)
        except Exception as exc:
            self.show_error(str(exc))

    def update_programmer_outputs(self):
        a_text = self.programmer_value_a.text().strip()
        b_text = self.programmer_value_b.text().strip()

        if not a_text:
            self.programmer_binary.setText("-")
            self.programmer_octal.setText("-")
            self.programmer_hex.setText("-")
            self.programmer_bitwise.setText("-")
            return

        try:
            a = int(a_text)
            self.programmer_binary.setText(bin(a))
            self.programmer_octal.setText(oct(a))
            self.programmer_hex.setText(hex(a).upper())

            if b_text:
                b = int(b_text)
                op = self.programmer_bitop.currentText()
                if op == "AND":
                    result = a & b
                elif op == "OR":
                    result = a | b
                else:
                    result = a ^ b
                self.programmer_bitwise.setText(f"{result} ({bin(result)})")
            else:
                self.programmer_bitwise.setText("Enter integer B to compute bitwise result")
        except Exception:
            self.programmer_binary.setText("Invalid input")
            self.programmer_octal.setText("Invalid input")
            self.programmer_hex.setText("Invalid input")
            self.programmer_bitwise.setText("Invalid input")

    def set_active_calc_field(self, field):
        self.active_calc_field = field
        if field is self.calc_input_a:
            self.target_a.setChecked(True)
        else:
            self.target_b.setChecked(True)

    def eventFilter(self, obj, event):
        if event.type() == QtCore.QEvent.Type.FocusIn:
            if obj in (self.calc_input_a, self.calc_input_b):
                self.set_active_calc_field(obj)
        return super().eventFilter(obj, event)

    def press_keypad_button(self, text):
        field = self.active_calc_field or self.calc_input_a
        current = field.text()

        if text == "C":
            field.clear()
            return

        if text == "⌫":
            field.setText(current[:-1])
            return

        if text == "+/-":
            if not current:
                return
            if current.startswith("-"):
                field.setText(current[1:])
            else:
                field.setText("-" + current)
            return

        if text == "Ans":
            if self.last_calc_answer == "":
                return
            field.insert(str(self.last_calc_answer))
            return

        field.insert(text)

    def parse_float(self, field: QtWidgets.QLineEdit) -> float:
        text = field.text().strip()
        if not text:
            raise ValueError("Please enter a numeric value")
        return float(text)

    def show_error(self, message: str):
        QtWidgets.QMessageBox.critical(self, "Error", message)
        self.status.showMessage(message, 6000)


def main():
    app = QtWidgets.QApplication(sys.argv)
    window = ProCalculatorGUI()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()