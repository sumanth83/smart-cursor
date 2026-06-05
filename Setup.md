# Smart Cursor Setup Guide

## Prerequisites

Ensure Python is already installed on your machine.

To check if Python is installed:
```bash
python --version
```

## Installation Steps

1. **Create a project folder**
   ```bash
   mkdir Screen
   cd Screen
   ```
   _(folder name is up to you)_

2. **Create a Python file**
   
   Create a file named `screen.py` (or any name with `.py` extension)

3. **Copy the code**
   
   Copy the content from `screen.py` into your newly created Python file.

4. **Install dependencies**
   
   Open command line in your project folder and execute:
   ```bash
   pip install pyautogui
   ```

## Running the Application

Execute the Python script:
```bash
python screen.py
```

The cursor will start moving automatically.

## Stopping the Application

To stop the cursor movement:
- Click on the command line window
- Press `Ctrl+C`

## Using in Other Projects

No need to install dependencies each and every time in your project repo.

Simply:
1. Insert the `screen.py` file into your project repository
2. Execute in command line:
   ```bash
   python screen.py
   ```
