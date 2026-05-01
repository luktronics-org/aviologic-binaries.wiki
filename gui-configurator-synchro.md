# Synchro Configurator

The **Synchro Configurator** is a two-page wizard that opens in the **Interfaces** tab when you add or edit a Synchro-type device. It guides you through defining the board's functions, assigning hardware channels, and calibrating the zero offset for each function.

![Synchro Configurator Overview](images/synchro-configurator-overview.png)

---

## Table of Contents

1. [How to Open the Configurator](#1-how-to-open-the-configurator)
2. [Page 1 — Board & Function Configuration](#2-page-1--board--function-configuration)
   - 2.1 [Board Overview Panel](#21-board-overview-panel)
   - 2.2 [General Configuration](#22-general-configuration)
   - 2.3 [Function Configuration](#23-function-configuration)
   - 2.4 [Functions Overview Table](#24-functions-overview-table)
   - 2.5 [Available Function Types](#25-available-function-types)
   - 2.6 [Page 1 Navigation](#26-page-1-navigation)
3. [Page 2 — Offset & Filter Calibration](#3-page-2--offset--filter-calibration)
   - 3.1 [Functions List with Offset](#31-functions-list-with-offset)
   - 3.2 [Composite Dial](#32-composite-dial)
   - 3.3 [Offset Configuration](#33-offset-configuration)
   - 3.4 [Filter Configuration](#34-filter-configuration)
   - 3.5 [Page 2 Navigation](#35-page-2-navigation)
4. [Validation and Error Messages](#4-validation-and-error-messages)

---

## 1. How to Open the Configurator

1. Go to **Status › Avionics Interfaces**.
2. Select a Synchro-type device from the device table.
3. Click **Add Interface** (for a new device) or **Edit** (for an existing configuration).

The **Interfaces** tab opens automatically and shows the Synchro Configurator at Page 1.

> **Note:** While the configurator is open, the other sub-tabs in the **Interfaces** tab are locked to prevent accidental navigation away. Click **Cancel** or complete the wizard to unlock them.

---

## 2. Page 1 — Board & Function Configuration

Title: **"Synchro Device - Configure Page 1"**

![Synchro Configurator Page 1](images/synchro-configurator-page1.png)

This page is divided into two panels: the **Board Overview** on the left and the **Configuration** on the right.

---

### 2.1 Board Overview Panel

The left panel shows a diagram of the synchro board alongside **10 small channel indicators** (numbered 0 to 9):

| Channel State | Colour |
|---|---|
| **Available** | Cyan with highlighted border |
| **Assigned** | Grey |

As you add functions and assign channel numbers, the corresponding channel indicators turn grey to show they are in use. This gives an immediate visual confirmation of what is available.

---

### 2.2 General Configuration

| Field | Description |
|---|---|
| **Board Name** | A unique name for this synchro board. Must not be empty and may only contain letters, numbers, and underscores (`_`) |
| **Enable External 400 Hz Sync** | Check this if the board should use an external 400 Hz synchronisation signal instead of its internal reference |
| **Enable Interface** | Master on/off switch for this board. Uncheck to prevent the board from starting even when configured |

---

### 2.3 Function Configuration

Each **function** defines how one group of channels is used. Fill in the function form and click **Add Function** to add it to the board.

| Field | Description |
|---|---|
| **Function** | Select the physical measurement type from the dropdown (see [Available Function Types](#25-available-function-types)) |
| **Output / Phase** (X / Y / Z) | Enter the hardware channel number for each phase. The number of active phase fields changes automatically depending on the selected function type |
| **Variable Name** | A unique name for the value this function will expose to the system. May only contain letters, numbers, and underscores. Must be unique across the entire system |
| **Smoother** | A decimal smoothing constant (0.0001 – 0.005). Lower values produce a smoother but slower-responding output |
| **Enable On Start** | If checked, this function starts producing data as soon as the board connects |
| **Voltage** panel | A read-only display showing the expected minimum/maximum voltage and units (VDC or VAC RMS) for the selected function |

**Buttons within Function Configuration:**

| Button | Description |
|---|---|
| **Reset** | Clears all fields in the Function Configuration form without affecting already-added functions |
| **Add Function** | Validates the form and adds the function to the overview table. If you are editing an existing function, the button label changes to **Save** |

---

### 2.4 Functions Overview Table

The table at the bottom lists all defined functions with seven columns:

| Column | Description |
|---|---|
| **ID** | Sequential identifier |
| **Function** | Function type |
| **Channels** | Channel numbers assigned |
| **Variable Name** | The exposed variable name |
| **Enable** | Whether the function is enabled on start |
| **Voltage** | Expected operating voltage |
| **Smoothing** | Configured smoothing constant |

**Table action buttons:**

| Button | Description |
|---|---|
| **Edit** | Loads the selected function's data back into the Function Configuration form for modification |
| **Delete** | Removes the selected function from the table |

---

### 2.5 Available Function Types

| Function Type | Phases Used | Description |
|---|---|---|
| **ANALOG** | 1 (X) | Single-channel analogue signal |
| **OUTPUT_REF_400HZ** | 1 (X) | 400 Hz reference output |
| **SYNCHRO_2_PHASE** | 2 (X, Y) | Standard 2-phase synchro |
| **SYNCHRO_3_PHASE** | 3 (X, Y, Z) | Standard 3-phase synchro (e.g. compass, heading) |
| **RESOLVER_NO_MOD** | 2 (X, Y) | Resolver without modulation |
| **RVDT_1_PHASE** | 1 (X) | Rotary Variable Differential Transformer |
| **TACHOMETER_2_PHASE** | 2 (X, Y) | 2-phase tachometer |
| **TACHOMETER_3_PHASE** | 3 (X, Y, Z) | 3-phase tachometer |

---

### 2.6 Page 1 Navigation

| Button | Action |
|---|---|
| **Previous** | Disabled on page 1 |
| **Cancel** | Discards all changes and returns to the Status tab |
| **Save + Continue** | Validates the board name, saves an intermediate configuration file, enables the device, and advances to Page 2 |

---

## 3. Page 2 — Offset & Filter Calibration

Title: **"Synchro Device - Configure Page 2 - Offset"**

![Synchro Configurator Page 2](images/synchro-configurator-page2.png)

This page lets you calibrate the zero offset for each function (so the software matches the physical instrument's reading) and tune the digital filter.

---

### 3.1 Functions List with Offset

The table on the left lists all functions defined on page 1, with the additional columns:

| Column | Description |
|---|---|
| **Offset** | The currently saved zero-offset value for this function |
| **Value** | The live current reading from the hardware (updates in real time) |

Click a row to select it and enable the calibration controls on the right.

A **Device Status** text box above the list shows the live connection state of the physical board. The **Reload** button next to it forces a reconnect attempt.

---

### 3.2 Composite Dial

The **Composite Dial** widget is a large interactive circular dial displayed in the centre of the right panel.

![Composite Dial](images/synchro-composite-dial.png)

Its purpose is to aid in zero-offset calibration:

1. Physically set the connected aircraft instrument (e.g. the compass rose or altimeter pointer) to a known reference position.
2. Rotate the on-screen dial to match the reading displayed on the physical instrument.
3. Click **Use as Offset** (see below).

The dial provides a visual reference so that what you see on screen matches what the physical sensor is currently outputting.

---

### 3.3 Offset Configuration

| Control | Description |
|---|---|
| **Use as Offset** button | Captures the current dial angle as the zero-offset for the selected function. The offset is stored in the configuration and applied at runtime |

After clicking **Use as Offset**, the **Offset** column in the functions list updates to reflect the new value.

---

### 3.4 Filter Configuration

The **Filter Configuration** group allows adjusting the digital filter constant that smooths the raw sensor signal.

| Control | Description |
|---|---|
| **Filter slider** | Drag to adjust the filter strength. Moving left = less filtering (faster response); moving right = more filtering (smoother output) |
| **Apply** button | Sends the new filter value to the physical device immediately — no need to save first. This allows real-time tuning while watching the live value |

---

### 3.5 Page 2 Navigation

| Button | Action |
|---|---|
| **Previous** | Returns to Page 1 to modify the board and function definitions |
| **Cancel** | Discards all page 2 changes and returns to the Status tab |
| **Save + Finish** | Writes the final configuration file, reloads the device with the new settings, and exits the configurator back to the Status tab |

---

## 4. Validation and Error Messages

The configurator validates all inputs before allowing you to proceed. The following error dialogs may appear:

| Error | Cause |
|---|---|
| *"Board Name setting cannot be empty"* | The Board Name field was left blank |
| *"Board Name has illegal characters"* | The Board Name contains spaces or special characters |
| *"Variable Name setting cannot be empty"* | The Variable Name field was left blank |
| *"Variable Name has illegal characters"* | The Variable Name contains disallowed characters |
| *"Variable Name is already in use"* | Another function (or device) already uses this variable name |
| *"Selected channel X is already in use"* | The chosen channel number is already assigned to another function |

---

## Related Pages

- [Avionics Interfaces](gui-status-avionics-interfaces) — Where you select a device to configure
- [ARINC 429 Configurator](gui-configurator-arinc429) — The equivalent wizard for ARINC 429 devices
- [Variables & Datarefs](gui-status-vars-datarefs) — Where the configured variable names appear after the device is running
