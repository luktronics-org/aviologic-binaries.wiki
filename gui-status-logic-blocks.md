# Logic Blocks

The **Logic Blocks** sub-tab (Status › Sub-tab 2) manages user-written Python automation files — called logic blocks — that run inside the application to implement custom data mapping, instrument calculations, and simulation automation.

![Logic Blocks Panel](images/status-logic-blocks.png)

---

## Table of Contents

1. [Overview](#1-overview)
2. [Logic Files Path](#2-logic-files-path)
3. [Logic Tree](#3-logic-tree)
4. [Status Icons](#4-status-icons)
5. [Messages Area and Debug Output](#5-messages-area-and-debug-output)
6. [Action Buttons](#6-action-buttons)
7. [Right-Click Context Menu](#7-right-click-context-menu)
8. [Keyboard Shortcuts](#8-keyboard-shortcuts)
9. [Creating a New Logic File](#9-creating-a-new-logic-file)

---

## 1. Overview

Each row in the logic tree represents one `.py` logic file found in the configured logic folder. Files can be individually started, stopped, enabled, or disabled without affecting others. When a logic file encounters a Python error, it moves to an **Error** state and the exception is shown in the Messages area.

---

## 2. Logic Files Path

At the top of the panel a read-only text box shows the **folder path** where logic `.py` files are stored. This path is set in [Settings](gui-settings-logs).

---

## 3. Logic Tree

Each logic file occupies one row with four columns:

| Column | Description |
|---|---|
| **Name** | Filename of the logic script (without the `.py` extension) |
| **Status** | Current execution state (see icons below) |
| **Run Time** | Three timing values: `execution_time, delay_time (M:max_delay)` in milliseconds. Useful for identifying scripts that are running slow |
| **Version** | Version string declared inside the logic file (if any) |

The tree is sortable by clicking any column header.

---

## 4. Status Icons

| Icon | State | Meaning |
|---|---|---|
| Green play | **Running** | The logic file is executing normally every cycle |
| Grey square | **Stopped** | The file is loaded but not running |
| Dark grey | **Disabled** | The file is excluded from loading on startup and cannot be started |
| Red circle | **Error** | The script raised an exception; details appear in the Messages area |

---

## 5. Messages Area and Debug Output

Below the logic tree a **Messages** panel shows contextual output for the selected logic file:

- If the file is in **Error** state, the full Python traceback is shown here.
- If the file has **debug mode enabled**, all `print()` calls made by that script appear here in real time.

### Text Filter

A filter input box is displayed above the Messages area. Type any text to narrow down the displayed output to lines containing that text. Use the **×** button to clear the filter.

---

## 6. Action Buttons

| Button | Description |
|---|---|
| **Reload All** | Scans the logic folder for new `.py` files and reloads all existing ones |
| **Stop All** | Stops all currently running logic files |
| **Add Logic** | Opens a dialog to enter a name for a new logic file. A template script is created automatically in the logic folder |
| **Enable** / **Disable** | Toggles the selected file between enabled and disabled state |
| **Start** / **Stop** | Starts or stops the selected logic file. The button label switches to reflect what action will happen |
| **Reload** | Reloads the selected file and auto-starts it |

---

## 7. Right-Click Context Menu

Right-clicking any row opens a context menu with the full set of available actions:

![Logic Context Menu](images/status-logic-context-menu.png)

| Section | Menu Item | Shortcut | Description |
|---|---|---|---|
| — | **Start** or **Stop** | `Ctrl+S` | Toggle execution of the selected file |
| — | **Reload** | `Ctrl+R` | Reload and restart the selected file |
| — | **Enable** / **Disable** | `Ctrl+E` | Toggle enabled/disabled state |
| **Debugging** | **DEBUG Enable** | `Ctrl+D` | Enable `print()` debug output for this file |
| **Debugging** | **DEBUG Disable** | `Ctrl+D` | Disable debug output |
| **Editing** | **Open in Editor** | `Ctrl+O` | Open the `.py` file in the system default code editor |
| **Editing** | **Duplicate** | `Ctrl+Y` | Create a copy of the file under a new name (prompts for name) |
| **Editing** | **Delete** | `Del` | Delete the selected logic file from disk |
| **All Files** | **Start All** | `Ctrl+Shift+S` | Start all enabled logic files |
| **All Files** | **Stop All** | `Ctrl+Shift+X` | Stop all running logic files |
| **All Files** | **Reload All** | `Ctrl+Shift+R` | Reload all logic files |
| **All Files** | **Enable All** | `Ctrl+Shift+E` | Enable all logic files |
| **All Files** | **Disable All** | `Ctrl+Shift+D` | Disable all logic files |
| **Additional** | **Create New File** | `Ctrl+N` | Create a new logic file (same as Add Logic button) |
| **Additional** | **Debug Window** | — | Opens a floating **Stdout Console** window showing all debug print output from all files |

---

## 8. Keyboard Shortcuts

Keyboard shortcuts are active when the logic tree has focus (click it first):

| Shortcut | Action |
|---|---|
| `Ctrl+S` | Start or Stop the selected file |
| `Ctrl+R` | Reload the selected file |
| `Ctrl+E` | Enable or Disable the selected file |
| `Ctrl+D` | Toggle debug mode for the selected file |
| `Ctrl+O` | Open the selected file in the system code editor |
| `Del` | Delete the selected file |
| `Ctrl+Y` | Duplicate the selected file |
| `Ctrl+N` | Create a new logic file |
| `Ctrl+Shift+S` | Start all files |
| `Ctrl+Shift+X` | Stop all files |
| `Ctrl+Shift+E` | Enable all files |
| `Ctrl+Shift+D` | Disable all files |
| `Ctrl+Shift+R` | Reload all files |

---

## 9. Creating a New Logic File

1. Click **Add Logic** or press `Ctrl+N`.
2. Enter a name in the dialog that appears.
   - The name must not be empty.
   - Only letters, numbers, and underscores (`_`) are allowed.
   - If a file with that name already exists, a warning is shown.
3. Click **OK**. A template `.py` file is created in the logic folder and appears immediately in the tree.
4. Click **Open in Editor** (`Ctrl+O`) to edit the file in your preferred code editor.

---

## Related Pages

- [Main Window Overview](gui-intro) — Overall layout
- [Variables & Datarefs](gui-status-vars-datarefs) — Live variable values that logic files can read and write
- [Logic Block Programming](logic-programming) — How to write logic files: file structure, lifecycle, and data access
- [Logic API Reference](arinc-logic-api) — Python API for reading and writing ARINC 429 labels in logic files
