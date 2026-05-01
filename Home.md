# Aviologic — Documentation

**Aviologic** is a professional aviation simulation software for configuring, monitoring, and driving ARINC 429 bus equipment, synchro devices, and multiple flight simulator integrations. It runs on multiple operating systems and provides a graphical interface for real-time control without requiring any programming knowledge for day-to-day use.

![Main Application Window](images/main-window-overview.png)

---

## Quick Start

On first launch the application window opens with **four main tabs** across the top. All connected hardware devices and running logic blocks are visible under the **Status** tab. Configuration wizards are found under the **Interfaces** tab, and application settings are under **Settings**.

> **Tip:** The coloured icon in the top-right corner of the window reflects the overall health of the application. Green = all OK, yellow = warning, red = error. Click it at any time to jump directly to the Logs tab.

---

## Documentation Map

### Overview

| Page | Description |
|---|---|
| [Main Window Overview](gui-intro) | Application window structure, tab layout, status bar, and system tray behaviour |

### Status Tab

The **Status** tab is the operational dashboard. It is divided into four sub-tabs, all updated automatically every second.

| Page | Description |
|---|---|
| [Avionics Interfaces](gui-status-avionics-interfaces) | Monitor and control all connected hardware devices |
| [Logic Blocks](gui-status-logic-blocks) | Start, stop, reload, and debug custom logic automation files |
| [Simulator Interface](gui-status-simulator) | Configure and monitor flight simulator connections |
| [Variables & Datarefs](gui-status-vars-datarefs) | Live view of all interface variables and simulator datarefs |

### Interfaces Tab

The **Interfaces** tab contains configuration wizards and tools that open automatically when you add or edit a device from the Status tab.

| Page | Description |
|---|---|
| [Synchro Configurator](gui-configurator-synchro) | Step-by-step wizard for configuring a synchro device — channels, functions, offset, and filter |
| [ARINC 429 Configurator](gui-configurator-arinc429) | Configure ARINC 429 device channels, speeds, modes, and equipment links |
| [ARINC Equipment Editor](gui-equipment-editor) | Create and edit ARINC 429 equipment definition files (label dictionaries) |
| [Firmware Update](gui-firmware-update) | Upload new firmware to connected hardware devices |

### Settings & Logs

| Page | Description |
|---|---|
| [Settings & Logs](gui-settings-logs) | Set configuration paths, toggle startup behaviour, and view the live application log |

---

## Key Concepts

| Term | Meaning |
|---|---|
| **Device / Interface** | A physical hardware board (ARINC 429 card or Synchro board) connected to the PC over the local network |
| **Logic Block** | A user-written Python script that runs inside the application to implement custom automation or data mapping |
| **Simulator** | A flight simulator (X-Plane, FSX/P3D via FSUIPC, ProSim, PSX) connected for live data exchange |
| **Equipment File** | A JSON definition file describing the ARINC 429 labels a specific avionics unit transmits or receives |
| **Dataref** | A named variable exposed by the flight simulator (e.g. `sim/cockpit/gear/gear_status`) |
| **Interface Variable** | A named engineering value published by a hardware interface (e.g. altitude in feet, heading in degrees) |
| **UUID** | Unique identifier permanently assigned to each physical hardware board |

---

## Supported Simulators

| Simulator | Notes |
|---|---|
| **X-Plane 11 / 12** | Full read/write dataref support; automatic discovery mode available |
| **FSX / Prepar3D** | Via FSUIPC middleware (Windows only) |
| **ProSim** | Windows only |
| **PSX** | Network-based connection |

---

## Logic Block Programming

Logic Blocks are Python scripts that run inside the application to bridge avionics hardware with flight simulators. The programming guide covers the full lifecycle, data access API, and worked examples — applicable to ARINC 429, synchro, and any other supported interface.

| Page | Description |
|---|---|
| [Overview & Concepts](logic-programming) | File structure, the `Logic` class, lifecycle methods (`__init__`, `update`, `close`), and framework-injected attributes |
| [Reading & Writing Data](logic-data-access) | `self.vars`, `self.datarefs` (ProSim, PSX, X-Plane), `self.devices` (raw queue, manual TX), and `self.sim` |
| [API Quick Reference](logic-reference) | Instance attributes (`version`, `loop_period_ms`), Python imports, debug output, and error handling |
| [Examples & Patterns](logic-examples) | Five complete worked examples plus tips for caching, edge detection, change detection, and shared namespaces |

---

## Learn ARINC 429

ARINC 429 is the avionics data bus standard used by most commercial aircraft since the 1980s. These pages explain the standard from first principles — no hardware required to benefit from the background knowledge.

| Page | Description |
|---|---|
| [What is ARINC 429?](arinc-intro) | Physical layer, word structure, data encoding types, SSM/SDI fields, and bus timing |
| [Standard Labels Reference](arinc-standard-labels) | Complete label code assignment tables for BCD, FCU, radio altimeter, ADC, discrete, IRS/AHRS, and maintenance ranges |

---

## ARINC 429 in Aviologic

Detailed references for working with ARINC 429 inside the Aviologic toolchain — equipment definition files and the Python API for logic file authors.

| Page | Description |
|---|---|
| [Equipment File Format](arinc-equipment-file-format) | JSON format reference for equipment definition files: channels, label entries, BNR/BCD/DISCRETE field specs |
| [Logic API Reference](arinc-logic-api) | Python API for creating, reading, and writing ARINC 429 label objects inside Logic Block scripts |

---

## Simulator Configuration

Reference for the JSON configuration files that control how the application connects to each flight simulator and which variables are exposed to Logic Block scripts.

| Page | Description |
|---|---|
| [Configuration Files](sim-config-files) | File format reference for X-Plane, ProSim, and PSX simulator config files: connection fields, dataref aliases, data types, and known limitations |

---

## Using AI Assistance

The wiki documentation for Logic Block files, equipment definition files, and simulator config files can be used directly as context for AI assistants (ChatGPT, Claude, GitHub Copilot, etc.) to generate and edit those files accurately.

| Page | Description |
|---|---|
| [AI Assistant Guide](ai-guide) | How to provide wiki pages as context, which pages to use for each file type, and ready-to-use example prompts |

---

## Application Requirements

- **Operating System:** Windows (primary); Linux/macOS with limited support
- **Python:** 3.12 or higher (when running from source)
- **Hardware:** Compatible ARINC 429 and Synchro boards (optional — the app also works in simulation-only mode)
