# Avionics Interfaces

The **Avionics Interfaces** sub-tab (Status › Sub-tab 1) is the central panel for monitoring and managing all hardware devices connected to the application.

![Avionics Interfaces Panel](images/status-avionics-interfaces.png)

---

## Table of Contents

1. [Overview](#1-overview)
2. [Device Configuration Path](#2-device-configuration-path)
3. [Device Table](#3-device-table)
4. [Status Icons](#4-status-icons)
5. [Messages Area](#5-messages-area)
6. [Action Buttons](#6-action-buttons)
7. [Right-Click Context Menu](#7-right-click-context-menu)

---

## 1. Overview

This panel shows a live table of all devices that have been configured in the application. Each row represents one physical hardware board. The table refreshes every second, updating connection status, IP address, and other live fields.

---

## 2. Device Configuration Path

At the top of the panel a read-only text box shows the **folder path** where device configuration files (`.json`) are stored. This path is set in [Settings](gui-settings-logs).

---

## 3. Device Table

Each device occupies one row. The table has the following columns:

| Column | Description |
|---|---|
| **Name** | User-assigned name for the device |
| **Product** | Hardware product identifier (e.g. `ARI-10`) |
| **Type** | Device type: `ARINC` or `SYNCHRO` |
| **UUID** | Unique hardware identifier permanently assigned to the board |
| **Serial Nr.** | Serial number of the hardware |
| **MAC** | MAC address of the board's network interface |
| **Status** | Current connection and operational state (see icons below) |
| **IP** | Current IP address of the board on the local network |
| **FW Ver.** | Firmware version currently running on the board |
| **HW Ver.** | Hardware revision of the board |
| **Config File** | Name of the configuration file associated with this device |

All columns resize automatically to fit their content.

> **Tip:** Right-click the **UUID** column to copy a device UUID to the clipboard, which is useful when filing support requests.

---

## 4. Status Icons

The **Status** column uses colour-coded icons to communicate device state at a glance:

| Icon | State | Meaning |
|---|---|---|
| Green circle | **OK** | Device connected and operating normally |
| Yellow triangle | **Warning** | Device connected with a non-critical issue |
| Red circle | **Error** | Device encountered an error; check the Messages area |
| Grey circle | **Offline** | Device not reachable on the network |
| Blue circle | **Connecting** | Application is attempting to connect to the device |
| Dark grey | **Disabled** | Device has been manually disabled and will not connect |

---

## 5. Messages Area

Below the device table, a read-only text area shows the **status details** for the currently selected device row, including:

- Status title
- Status description
- Full traceback if an error occurred

Click a row in the device table to load that device's message into this area.

---

## 6. Action Buttons

The buttons on the right side of the panel operate on the selected device. Most buttons are disabled when no device is selected.

| Button | Description |
|---|---|
| **Reload All** | Reloads the configuration files for all devices and reconnects each one |
| **Add Interface** / **Edit** | Opens the configuration wizard in the **Interfaces** tab. The label switches to **Edit** when the selected device already has a configuration file |
| **Enable** / **Disable** | Toggles the selected device on or off. A disabled device will not attempt to connect |
| **Find Me! ON** / **Find Me! OFF** | Activates a blinking LED on the physical board for 300 seconds to help identify it in a rack. Clicking again turns the LED off before the timer expires |
| **Reload** | Reloads the configuration for the selected device only and reconnects it |

---

## 7. Right-Click Context Menu

Right-clicking any row in the device table opens a context menu with additional actions:

![Device Context Menu](images/status-device-context-menu.png)

| Menu Item | Description |
|---|---|
| **Reload** | Reloads this device *(disabled if the device is currently Disabled)* |
| **Enable** | Enables the selected device |
| **Disable** | Disables the selected device |
| **Activate FIND ME!** | Starts the blinking LED identification on the physical board |
| **Copy UUID** | Copies the device UUID to the Windows clipboard |
| — | — |
| **Editing › Delete** | Permanently removes the device configuration file. **This action is immediate and has no confirmation dialog.** |
| — | — |
| **All Devices › Reload All** | Reloads all devices |
| **All Devices › Enable All** | Enables every configured device |
| **All Devices › Disable All** | Disables every configured device |

---

## Related Pages

- [Main Window Overview](gui-intro) — Overall layout
- [Synchro Configurator](gui-configurator-synchro) — Wizard opened when adding/editing a Synchro device
- [ARINC 429 Configurator](gui-configurator-arinc429) — Wizard opened when adding/editing an ARINC device
- [Firmware Update](gui-firmware-update) — Upload new firmware to a connected device
