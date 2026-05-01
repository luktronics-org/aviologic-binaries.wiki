# Main Window Overview

This page describes the overall layout of the AES Aviologic application window and the elements that are always visible regardless of which tab is active.

![Main Application Window](images/main-window-overview.png)

---

## Table of Contents

1. [Window Layout](#1-window-layout)
2. [Top Bar](#2-top-bar)
3. [Main Tab Bar](#3-main-tab-bar)
4. [System Tray Behaviour](#4-system-tray-behaviour)
5. [Auto-Refresh](#5-auto-refresh)

---

## 1. Window Layout

The application window is divided into two persistent zones and a main content area:

```
┌──────────────────────────────────────────────────────────┐
│  [Status text]                  [Log icon]  [Version]    │  ← Top bar
├──────────────────────────────────────────────────────────┤
│  [ Status ]  [ Interfaces ]  [ Settings ]  [ Logs ]      │  ← Main tabs
├──────────────────────────────────────────────────────────┤
│                                                          │
│                   Tab content area                       │
│                                                          │
└──────────────────────────────────────────────────────────┘
```

Default window size: **1200 × 826 px** (resizable).

---

## 2. Top Bar

The top bar is always visible above all tabs and provides a quick at-a-glance system status.

![Top Bar](images/top-bar.png)

| Element | Description |
|---|---|
| **Status text** | Short plain-language message describing the current application state |
| **Log icon button** | Colour-coded icon reflecting the highest unacknowledged log level. Click to jump to the **Logs** tab and reset the icon to green |
| **Version label** | Displays the currently installed software version (e.g. `v2.6.0`) |

### Log Icon Colours

| Colour | Meaning |
|---|---|
| Green | Everything running normally — no warnings or errors |
| Yellow | At least one warning has been logged since last acknowledged |
| Red | At least one error has been logged since last acknowledged |

> **Tip:** Clicking the log icon navigates to the **Logs** tab and resets the icon back to green. This is the fastest way to check what happened.

---

## 3. Main Tab Bar

The application is organised into four top-level tabs:

| Tab | Purpose |
|---|---|
| **Status** | The main operational dashboard — device health, logic blocks, simulator state, and live variable values |
| **Interfaces** | Configuration wizards for adding or editing devices; also contains the Equipment Editor and Firmware Update tool |
| **Settings** | Application-level settings such as the configuration folder path and startup behaviour |
| **Logs** | Live application log output (all events and messages) |

> **Note:** The **Interfaces** tab is locked (grayed out) while a configuration wizard is active to prevent conflicting changes. The lock is released automatically when the wizard is saved or cancelled.

---

## 4. System Tray Behaviour

When the application window is **minimised or closed** using the window's close button, the application does not quit — it hides to the **Windows system tray**.

![System Tray Icon](images/system-tray.png)

| Action | Result |
|---|---|
| **Single-click** tray icon | Toggle: show the window if hidden, hide it if visible |
| **Right-click** tray icon | Opens a small context menu with Show / Quit options |

> All background processes (device communication, logic execution, simulator connection) continue running while the window is hidden.

---

## 5. Auto-Refresh

The **Status** tab updates its displayed values every **1 second** while the application window is visible. The refresh timer:

- **Starts** when the window is shown (from tray or normal launch)
- **Stops** when the window is hidden to the system tray
- Only updates the **currently active sub-tab** within the Status tab (not all four at once)

This means switching between Status sub-tabs immediately shows up-to-date data.

---

## Related Pages

- [Avionics Interfaces](gui-status-avionics-interfaces) — Status tab › Sub-tab 1
- [Logic Blocks](gui-status-logic-blocks) — Status tab › Sub-tab 2
- [Simulator Interface](gui-status-simulator) — Status tab › Sub-tab 3
- [Variables & Datarefs](gui-status-vars-datarefs) — Status tab › Sub-tab 4
- [Settings & Logs](gui-settings-logs) — Settings and Logs tabs
