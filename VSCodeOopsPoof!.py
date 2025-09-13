import json
from pathlib import Path

# Define the path to settings.json
SETTINGS_PATH = Path(r"")

# The customizations to toggle
COLOR_CUSTOMIZATIONS = {
    "editorError.background": "#ffffff00",
    "editorError.border": "#ffffff00",
    "editorError.foreground": "#ffffff00",
    "editorWarning.background": "#ffffff00",
    "editorWarning.border": "#ffffff00",
    "editorWarning.foreground": "#ffffff00",
    "editorOverviewRuler.errorForeground": "#ffffff00"
}


def toggle_color_customizations():
    if not SETTINGS_PATH.exists():
        print(f"Error: {SETTINGS_PATH} not found.")
        return

    # Read current settings
    with open(SETTINGS_PATH, 'r', encoding='utf-8') as f:
        try:
            data = json.load(f)
        except json.JSONDecodeError as e:
            print(f"Error: Invalid JSON in settings.json: {e}")
            return

    # Get current color customizations
    color_custom = data.get("workbench.colorCustomizations", {})

    # Check if ALL target customizations are already set to #ffffff00
    all_match = all(
        color_custom.get(key) == "#ffffff00"
        for key in COLOR_CUSTOMIZATIONS.keys()
    )

    if all_match:
        # Remove the customizations (toggle OFF)
        for key in COLOR_CUSTOMIZATIONS:
            color_custom.pop(key, None)
        print("Disabled error/warning highlights.")
    else:
        # Update or add the customizations (toggle ON)
        if "workbench.colorCustomizations" not in data:
            data["workbench.colorCustomizations"] = {}
        data["workbench.colorCustomizations"].update(COLOR_CUSTOMIZATIONS)
        print("Enabled transparent error/warning highlights.")

    # If colorCustom is now empty, remove it
    if not data["workbench.colorCustomizations"]:
        data.pop("workbench.colorCustomizations")

    # Write back to file
    with open(SETTINGS_PATH, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

    print(f"Updated {SETTINGS_PATH}")


if __name__ == "__main__":
    toggle_color_customizations()
    input("Press Enter to exit...")