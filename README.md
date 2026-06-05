# 🖱️ Smart Cursor

An automated cursor control tool that simulates mouse movements and clicks to keep your system active and prevent idle timeouts.

## 📋 Overview

Smart Cursor is a lightweight Python application that automatically moves your mouse cursor and performs clicks at predefined coordinates. This tool is useful for preventing your computer from going into sleep mode, keeping chat applications active, or maintaining an active status during long-running tasks.

## ✨ Features

- 🎯 **Automated Mouse Control** - Moves cursor to specified coordinates with smooth transitions
- 🖱️ **Auto-Click Functionality** - Performs clicks at defined intervals
- ⏱️ **Customizable Delays** - Configure timing between actions
- 🔄 **Continuous Operation** - Runs indefinitely until manually stopped
- 🚀 **Easy to Use** - Simple setup and execution

## 🔧 Prerequisites

- Python 3.x installed on your machine
- pip (Python package manager)

To verify Python installation:
```bash
python --version
```

## 📦 Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/sumanth83/smart-cursor.git
   cd smart-cursor
   ```

2. **Install dependencies**
   ```bash
   pip install pyautogui
   ```

## 🚀 Usage

### Basic Usage

Run the script from the command line:
```bash
python screen.py
```

The cursor will immediately start moving and clicking at the predefined coordinates.

### Customizing Coordinates

Open `screen.py` and modify the coordinates in the `auto_click()` function:

```python
# Modify these values to match your screen positions
auto_click(1305, 435, delay=5)  # (x, y, delay_in_seconds)
```

**Finding Coordinates:**
- Use the PyAutoGUI display message box to find cursor positions:
  ```python
  import pyautogui
  print(pyautogui.position())  # Prints current cursor position
  ```

## ⏹️ Stopping the Application

To stop Smart Cursor:

1. Click on the command line window where the script is running
2. Press **`Ctrl + C`**

This will terminate the program immediately.

## 🎯 Use Cases

- **Prevent System Sleep** - Keep your computer active during downloads or uploads
- **Maintain Active Status** - Stay online in messaging applications during breaks
- **Automated Testing** - Simulate user interactions for basic UI testing
- **Presentation Mode** - Prevent screen timeout during presentations
- **Remote Work** - Keep remote desktop sessions active

## ⚙️ Configuration

### Adjusting Parameters

The `auto_click()` function accepts the following parameters:

| Parameter | Description | Default |
|-----------|-------------|---------|
| `x` | X-coordinate for click | 1305 |
| `y` | Y-coordinate for click | 435 |
| `delay` | Delay between actions (seconds) | 5 |

Example configuration:
```python
auto_click(x=1000, y=500, delay=10)  # Click at (1000, 500) every 10 seconds
```

## 📁 Project Structure

```
smart-cursor/
├── screen.py      # Main application script
├── Setup.md       # Detailed setup instructions
├── Setup.txt      # Additional setup notes
└── README.md      # Project documentation
```

## 🛡️ Important Notes

- ⚠️ **Use Responsibly** - This tool should be used ethically and in accordance with your organization's policies
- 🖥️ **Screen Resolution** - Coordinates are screen-specific; adjust them based on your display
- 🔒 **Security** - Ensure the script is not running unintended actions on sensitive applications
- 💡 **Testing** - Test coordinates in a safe environment before production use

## 🤝 Contributing

Contributions are welcome! Feel free to submit issues or pull requests to improve Smart Cursor.

## 📝 License

This project is open source and available for personal and educational use.

## 🙏 Acknowledgments

Built with [PyAutoGUI](https://pyautogui.readthedocs.io/) - A cross-platform GUI automation library for Python.

---

**⭐ If you find this project useful, please consider giving it a star on GitHub!**
