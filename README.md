# Pro Calculator System

Pro Calculator System is a Python desktop application built with PyQt6 that combines advanced calculator functionality with numeric conversions, currency conversions, networking tools, and programmer-focused number formatting.

## Features

- **Standard Calculator**
  - Add, subtract, multiply, divide
  - Square root calculations
  - Power/exponent operations
  - Factorial computation
  - On-screen numeric keypad with support for answer recall, clear, backspace, and sign toggle

- **Number Converter**
  - Convert values between binary, octal, decimal, and hexadecimal
  - Support for converting from any of the four bases to any other

- **Currency Converter**
  - Convert between currencies using built-in exchange rates
  - Supported currencies: USD, EUR, GBP, JPY, INR, KSH

- **Networking Tools**
  - Analyze an IPv4 address or CIDR network
  - Display network address, broadcast address, subnet mask, hostmask, total hosts, usable hosts, and binary network address

- **Programmer Mode**
  - Display integer values in binary, octal, and hexadecimal form
  - Perform bitwise operations: AND, OR, XOR
  - Update outputs instantly when values change

## Architecture

The app uses a modular design with a Qt-based GUI layer in `main.py` and reusable logic in the `core/` package.

- `main.py`: creates the PyQt6 application window, tabbed interface, input forms, and event handling.
- `core/basic.py`: implements basic arithmetic operations and advanced math functions.
- `core/converter.py`: handles base conversions between binary, octal, decimal, and hexadecimal.
- `core/currency.py`: converts amounts between currencies based on a static exchange rate table.
- `core/network.py`: computes IPv4 network and subnet information using the Python `ipaddress` module.

## How It Works

1. Launch the application with `python main.py`.
2. Use the tabbed interface to select the feature you want:
   - Calculator for arithmetic and math operations.
   - Number Converter for base conversions.
   - Currency Converter for currency exchange.
   - Networking Tools for CIDR analysis.
   - Programmer Mode for integer formatting and bitwise logic.
3. Enter values and click the action button to see results instantly.

## Installation

1. Create a Python virtual environment (recommended):
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
2. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
3. Run the app:
   ```powershell
   python main.py
   ```

## Skills Gained

- Building desktop GUI applications with **PyQt6**.
- Structuring code with a modular design separating UI and business logic.
- Implementing arithmetic operations and error handling for user input.
- Working with numeric base conversions and binary/octal/hex formatting.
- Applying currency conversion logic and managing exchange rate lookup.
- Using Python's `ipaddress` library to compute subnet and network details.
- Enhancing usability with a polished tabbed interface, input validation, and status messages.

## Notes

- Currency exchange rates are currently static and hard-coded in `core/currency.py`.
- Factorial only accepts non-negative integers and validates input accordingly.
- Networking analysis accepts both IPv4 addresses and CIDR notation.

## License

This project is provided as-is for learning and demonstration purposes.
