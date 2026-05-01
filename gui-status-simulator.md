# Simulator Interface

The **Simulator Interface** sub-tab (Status › Sub-tab 3) manages the connections to flight simulators and provides a live configuration editor for each simulator's settings.

![Simulator Interface Panel](images/status-simulator-interface.png)

---

## Table of Contents

1. [Overview](#1-overview)
2. [Simulator Files Path](#2-simulator-files-path)
3. [Simulator Tree](#3-simulator-tree)
4. [Status Icons](#4-status-icons)
5. [Messages Sub-tab](#5-messages-sub-tab)
6. [Configuration Sub-tab](#6-configuration-sub-tab)
7. [Right-Click Context Menu](#7-right-click-context-menu)

---

## 1. Overview

Each row in the simulator tree corresponds to a simulator configuration file. Only one simulator is typically active at a time, though the application can load multiple configurations. The panel is split between the tree at the top and a tabbed details area below it.

---

## 2. Simulator Files Path

At the top of the panel a read-only text box shows the **folder path** where simulator configuration files (`.json`) are stored. This path is set in [Settings](gui-settings-logs).

---

## 3. Simulator Tree

Each simulator entry has four columns:

| Column | Description |
|---|---|
| **Name** | Name assigned to this simulator configuration |
| **Status** | Current connection state (see icons below) |
| **Version** | Version of the simulator integration module |
| **Attributes** | Additional metadata about the simulator connection |

The tree is sortable by clicking any column header.

---

## 4. Status Icons

The status icons use the same colour convention as the rest of the application:

| Icon | State | Meaning |
|---|---|---|
| Green circle | **Connected** | Simulator is connected and data is flowing |
| Yellow triangle | **Warning** | Connected with a non-critical issue |
| Red circle | **Error** | Connection failed or an error occurred |
| Grey circle | **Offline / Disconnected** | Not connected to the simulator |
| Dark grey | **Disabled** | This simulator configuration is excluded from loading |

---

## 5. Messages Sub-tab

When a simulator entry is selected, the **Messages** sub-tab shows plain-text status information and any error messages reported by the simulator connection. This is the first place to look when a simulator is not connecting.

---

## 6. Configuration Sub-tab

The **Configuration** sub-tab shows an editable, tree-structured view of the selected simulator's JSON configuration. It activates automatically when a simulator entry is clicked.

![Simulator Configuration Editor](images/status-simulator-config-editor.png)

### Configuration Tree

The configuration tree presents all JSON parameters in a hierarchical view with three columns:

| Column | Description |
|---|---|
| **Parameter** | The configuration key name |
| **Value** | The current value — click to edit inline |
| **Info** | Validation hints or descriptions for this parameter |

### Inline Edit Widgets

Parameters use purpose-built editing controls:

| Parameter Type | Edit Control |
|---|---|
| On/Off flag | Checkbox |
| Integer number | Spin box with min/max limits |
| Decimal number | Spin box with decimal precision |
| Text string | Text input field |

### Special Field Validation

| Field | Validation Rule |
|---|---|
| **host** | Must be a valid IPv4 address (e.g. `192.168.1.10`) or the literal text `localhost`. Leave empty to enable **automatic discovery** mode (X-Plane only) |
| **port** | Must be a number between 1024 and 65535 |

### Buttons

| Button | Description |
|---|---|
| **Discard** | Reverts all unsaved changes back to the last saved state. If there are unsaved changes, a confirmation dialog appears: *"Do you want to discard the changes?"* |
| **Save + Reload** | Writes the modified configuration to disk and immediately reloads the simulator connection with the new settings |

> **Tip:** After editing the host or port, always click **Save + Reload** to apply the changes. The simulator will reconnect automatically.

---

## 7. Right-Click Context Menu

Right-clicking a simulator row provides quick access to common actions:

| Menu Item | Description |
|---|---|
| **Reload** | Reloads this simulator configuration and reconnects |
| **Enable** | Enables the selected simulator configuration |
| **Disable** | Disables the selected simulator configuration (it will no longer attempt to connect) |

---

## Supported Simulators

| Simulator | Notes |
|---|---|
| **X-Plane 11 / 12** | Leave `host` empty for automatic UDP discovery on the local network |
| **FSX / Prepar3D** | Requires FSUIPC to be running; Windows only |
| **ProSim** | Windows only |
| **PSX** | Network TCP connection |

---

## Related Pages

- [Main Window Overview](gui-intro) — Overall layout
- [Variables & Datarefs](gui-status-vars-datarefs) — Live dataref values from the connected simulator
- [Settings & Logs](gui-settings-logs) — Change the simulator configuration folder path
