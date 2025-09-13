# VSCode Error Highlight Toggle

A simple Python script that toggles Visual Studio Code error and warning highlights between transparent and default states.

## Description

This script modifies VSCode's `settings.json` file to either hide or show error and warning highlights by setting their colors to transparent (`#ffffff00`) or removing the customizations entirely.

## Features

- Toggles error/warning highlights with a single execution
- Preserves existing color customizations
- Safe JSON handling with error checking
- Non-destructive - removes customizations when toggling back to default

## Installation

1. Clone or download this repository
2. Ensure you have Python installed

### Recommended: Use as Standalone Executable

For easier distribution and use, it's recommended to compile this script into a standalone executable using PyInstaller:

```bash
pip install pyinstaller
pyinstaller --onefile VSCodeOopsPoof!.py
```

The executable will be created in the `dist` folder and can be run without requiring Python installation.

## Configuration

**Before running, you must set the correct path to your VSCode settings file:**

Edit the script and set `SETTINGS_PATH` to your VSCode `settings.json` location.

Example for Windows:
```python
SETTINGS_PATH = Path(r"C:\Users\YourUsername\AppData\Roaming\Code\User\settings.json")
```

## Usage

### As Python Script:
1. Configure the path in the script
2. Run the script:
   ```bash
   python VSCodeOopsPoof!.py
   ```

### As Standalone Executable:
1. Run the compiled executable directly
2. The script will either enable or disable transparent highlights
3. Don't need to restart VSCode to see the changes take effect

## What It Toggles

The script modifies these VSCode color customizations:
- Editor error background, border, and foreground
- Editor warning background, border, and foreground  
- Editor overview ruler error foreground
