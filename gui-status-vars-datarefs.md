# Variables & Datarefs

The **Variables & Datarefs** sub-tab (Status › Sub-tab 4) provides a live read-only monitor showing the current value of every variable published by hardware interfaces and every dataref received from the connected flight simulator.

![Variables and Datarefs Panel](images/status-vars-datarefs.png)

---

## Table of Contents

1. [Overview](#1-overview)
2. [Interfaces Variables Panel](#2-interfaces-variables-panel)
3. [Datarefs Panel](#3-datarefs-panel)
4. [Reading the Values](#4-reading-the-values)

---

## 1. Overview

The panel is divided into two side-by-side sections:

- **Left:** Interface Variables — values coming *from* hardware devices
- **Right:** Datarefs — values coming *from* the flight simulator

Both panels update every second and are fully expanded by default so all values are immediately visible.

---

## 2. Interfaces Variables Panel

This panel shows the live output of all configured hardware interfaces (ARINC 429 cards, Synchro boards, etc.).

![Interface Variables](images/status-iface-vars.png)

### Tree Structure

The tree has two levels:

- **Top-level rows** (highlighted in dark cyan) represent each **configured device** by name.
- **Child rows** represent each **variable** published by that device.

### Columns

| Column | Description |
|---|---|
| **Type** | The variable type (e.g. `BNR`, `BCD`, `DISCRETE`, `SYNCHRO`) |
| **Name** | The variable name as defined in the device configuration |
| **Value** | The current live engineering value (updates every second) |
| **Attributes** | Additional properties such as units, range, or flags |

---

## 3. Datarefs Panel

This panel shows the live values of all simulator datarefs that have been mapped in the simulator configuration file.

![Datarefs](images/status-datarefs.png)

### Tree Structure

The tree has two levels:

- **Top-level rows** (highlighted in dark cyan) represent each **configured simulator** by name.
- **Child rows** represent each **dataref** that the simulator is providing.

### Columns

| Column | Description |
|---|---|
| **Name** | The friendly name assigned to this dataref in the configuration |
| **Value** | The current live value received from the simulator (updates every second) |
| **Dataref** | The full dataref path string (e.g. `sim/cockpit2/gauges/indicators/airspeed_kts_pilot`) |
| **Attributes** | Additional metadata such as data type, units, or read/write direction |

---

## 4. Reading the Values

This panel is **read-only** — values cannot be edited here. It is intended for monitoring and verification:

- Check that a physical synchro or ARINC channel is producing the expected engineering value.
- Verify that a simulator dataref is being received at the correct value before writing logic to act on it.
- Diagnose missing data (a value stuck at `0` or `None` when the device is connected may indicate a configuration issue).

> **Note:** If a device is offline or disabled, its variables will still appear in the tree but their values will not update.

---

## Related Pages

- [Main Window Overview](gui-intro) — Overall layout
- [Avionics Interfaces](gui-status-avionics-interfaces) — Manage the hardware devices shown here
- [Simulator Interface](gui-status-simulator) — Configure the simulators whose datarefs appear here
- [Logic Blocks](gui-status-logic-blocks) — Logic files can read and write the variables and datarefs shown here
