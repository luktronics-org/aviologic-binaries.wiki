# Settings & Logs

This page covers both the **Settings** tab and the **Logs** tab, which handle application configuration and runtime log monitoring respectively.

---

## Table of Contents

1. [Settings Tab](#1-settings-tab)
   - 1.1 [Application Settings Path](#11-application-settings-path)
   - 1.2 [Configuration Folder Path](#12-configuration-folder-path)
   - 1.3 [Miscellaneous Options](#13-miscellaneous-options)
   - 1.4 [Saving Settings](#14-saving-settings)
2. [Logs Tab](#2-logs-tab)
   - 2.1 [Log Output Area](#21-log-output-area)
   - 2.2 [Log Format](#22-log-format)
   - 2.3 [Navigating to the Logs Tab](#23-navigating-to-the-logs-tab)

---

## 1. Settings Tab

The **Settings** tab (third tab in the main tab bar) contains the application-level configuration. Changes do not take effect until you click **Save**.

![Settings Tab](images/settings-general.png)

---

### 1.1 Application Settings Path

| Control | Description |
|---|---|
| **Read-only text box** | Displays the full filesystem path to the `settings.json` file where the application stores its configuration. This path cannot be changed — it is fixed to the user's application data folder |

This path is useful if you need to manually inspect or back up the settings file.

---

### 1.2 Configuration Folder Path

| Control | Description |
|---|---|
| **Editable text box** | The root folder that contains **all** configuration files: device configs, logic `.py` files, and simulator configs |

All three areas of the application — Avionics Interfaces, Logic Blocks, and Simulator Interface — look for their respective files within sub-folders of this path. Changing this path and saving will cause the application to look for files in the new location on next startup (or after a manual reload).

> **Tip:** Keep all configuration files under a single versioned folder so they can be backed up together (e.g. a folder under Git or a cloud sync folder).

---

### 1.3 Miscellaneous Options

| Option | Description |
|---|---|
| **Start Minimized** | When checked, the application launches directly to the system tray without showing the main window. Useful for machines that run the software as a background service |

---

### 1.4 Saving Settings

Click the **Save** button to write all current settings values to the `settings.json` file. Settings are not applied until saved.

> Changes to the **Configuration Folder Path** take full effect after restarting the application or performing a Reload All on each affected section.

---

## 2. Logs Tab

The **Logs** tab (fourth tab in the main tab bar) shows the complete live log output of the application, including all internal events, device connection messages, logic file output, simulator status messages, and error tracebacks.

![Logs Tab](images/logs-tab.png)

---

### 2.1 Log Output Area

The log output area is a **read-only, scrolling text panel** that receives all log entries in real time as the application runs. The font is fixed-width (Courier New, 11 pt) for easy reading.

The panel retains all log output for the current session — from application startup to the current moment. There is no built-in clear or export button; to save the log, select all text (`Ctrl+A`) and copy-paste it into a text editor.

---

### 2.2 Log Format

Each log line follows this format:

```
YYYY-MM-DD: HH:MM:SS.mmm: <module>: <level>: <message>
```

| Field | Description |
|---|---|
| `YYYY-MM-DD` | Date |
| `HH:MM:SS.mmm` | Time with milliseconds |
| `<module>` | The internal software module that produced this entry |
| `<level>` | Severity: `INFO`, `WARNING`, `ERROR`, or `DEBUG` |
| `<message>` | The log message text |

**Example:**
```
2026-04-28: 14:32:05.123: device_core: INFO: Device ARI-10-01 connected successfully
2026-04-28: 14:32:06.450: arinc_async: WARNING: No response from channel 3 within timeout
2026-04-28: 14:32:10.001: logic_base: ERROR: Logic 'heading_logic' raised an exception
```

---

### 2.3 Navigating to the Logs Tab

The quickest way to reach the Logs tab is via the **log icon button** in the [top bar](gui-intro#2-top-bar):

- When the icon is **yellow** or **red**, a warning or error has been logged since you last checked.
- **Clicking the icon** navigates immediately to the Logs tab and resets the icon back to green.

You can also click the **Logs** tab directly in the main tab bar at any time.

---

## Related Pages

- [Main Window Overview](gui-intro) — Top bar log icon and tab bar description
- [Avionics Interfaces](gui-status-avionics-interfaces) — Device connection messages appear in the log
- [Logic Blocks](gui-status-logic-blocks) — Logic errors and debug output appear in both the Messages area and the log
