# ARINC 429 Configurator

The **ARINC 429 Configurator** opens in the **Interfaces** tab when you add or edit an ARINC 429 device. It presents the complete device configuration as an interactive, colour-coded tree that you can edit inline. Real-time schema validation highlights any issues before you save.

![ARINC 429 Configurator](images/arinc429-configurator.png)

---

## Table of Contents

1. [How to Open the Configurator](#1-how-to-open-the-configurator)
2. [Configuration Tree](#2-configuration-tree)
3. [Colour Coding](#3-colour-coding)
4. [Inline Edit Widgets](#4-inline-edit-widgets)
5. [Schema Validation](#5-schema-validation)
6. [Common Configuration Tasks](#6-common-configuration-tasks)
7. [Saving and Exiting](#7-saving-and-exiting)

---

## 1. How to Open the Configurator

1. Go to **Status › Avionics Interfaces**.
2. Select an ARINC-type device from the device table.
3. Click **Add Interface** (for a new device) or **Edit** (for an existing configuration).

The **Interfaces** tab opens and shows the ARINC 429 Configurator.

> **Note:** While the configurator is open, the other sub-tabs in the **Interfaces** tab are locked. Click **Cancel** or **Save + Exit** to unlock them.

---

## 2. Configuration Tree

The configuration is displayed as a tree with three columns:

| Column | Description |
|---|---|
| **Parameter** | The configuration key name |
| **Value** | The current value — click to edit inline using the appropriate widget |
| **Info** | Validation status and description. Shows an error message if the value is invalid |

The tree is fully expanded by default. Click any row with an editable value to activate the inline edit control.

---

## 3. Colour Coding

Keys in the tree are colour-coded to help you navigate the configuration quickly:

| Colour | Parameter | Meaning |
|---|---|---|
| **Cyan** | `name` | Board name |
| **Bright turquoise** | `uuid` | Hardware UUID (read-only) |
| **Blue** | `type`, `product` | Device type and product identifier |
| **Gold** | `TX_channels` section | Transmit channel definitions |
| **Orange** | `RX_channels` section | Receive channel definitions |
| **Magenta** | `enable` | Master enable flag for the device or a channel |
| **Yellow** | Items under `link_equipment` | Equipment files linked to this channel |
| **Green** | Channel row with `enable = true` | An active channel |
| **Red** | Channel row with `enable = false` | An inactive (disabled) channel |

---

## 4. Inline Edit Widgets

Clicking a value cell activates the appropriate editor for that parameter type:

| Parameter | Edit Control | Notes |
|---|---|---|
| `enable` | **Checkbox** | Toggle on/off |
| `mode` (TX channel) | **Combo box** | Transmit mode options |
| `mode` (RX channel) | **Combo box** | Receive mode options (different list from TX) |
| `speed` | **Combo box** | Low speed / High speed |
| `name` | **Text input** | Free text (letters, numbers, underscore) |
| `description` | **Text input** | Free text |
| Integer values | **Spin box** | Bounded by min/max for that parameter |
| Float values | **Decimal spin box** | With configurable precision |
| `link_equipment` section | **+ button** | Click to add a new linked equipment entry |
| Individual `link_equipment` items | **Combo box** | Select from available equipment files + inline delete button |

### Linking Equipment Files

The `link_equipment` section of a channel tells the application which ARINC 429 equipment definition file to use for interpreting or generating labels on that channel.

- Click the **+** button on the `link_equipment` row to add a new entry.
- A combo box appears pre-populated with all `.json` equipment files found in the equipment directory.
- Select the appropriate file.
- To remove a linked file, hover over its row to reveal the **delete** button (×) and click it.

> **See also:** [ARINC Equipment Editor](gui-equipment-editor) for creating and editing equipment files.

---

## 5. Schema Validation

The configurator validates all values in real time as you type or make selections. Validation errors are shown directly in the tree:

| Indicator | Location | Meaning |
|---|---|---|
| Red **error** icon | The specific row with the problem | This value is invalid |
| Yellow **warning** icon | All ancestor rows up to the root | A descendant of this row has an error |
| Error text in **Info** column | The specific row | A human-readable explanation of what is wrong |

The following checks are performed automatically:

| Check | Error shown when… |
|---|---|
| Board name uniqueness | Another configured board uses the same name |
| Variable name uniqueness | Another channel uses the same variable name |
| Channel name uniqueness | Two channels within the device share the same name |
| Required fields | A required field is left empty |
| Value ranges | A number is outside the allowed min/max |

> **You cannot save a configuration that has validation errors.** Fix all highlighted rows before clicking **Save + Exit**.

---

## 6. Common Configuration Tasks

### Rename the Board

Click the value cell next to the `name` key (cyan) and type the new name.

### Enable or Disable the Device

Click the checkbox next to the top-level `enable` key (magenta) to toggle the master enable.

### Enable or Disable a Single Channel

Expand either `TX_channels` or `RX_channels`, then find the channel row and click its `enable` checkbox. Enabled channels are shown in **green**; disabled ones in **red**.

### Change Channel Speed or Mode

Expand the channel, click the `speed` or `mode` value, and select from the dropdown.

### Add or Remove an Equipment File Link

Expand the target channel, then expand its `link_equipment` section, and use the **+** button to add or the **×** button to remove entries.

---

## 7. Saving and Exiting

| Button | Action |
|---|---|
| **Cancel** | Discards all changes and returns to the Status tab with no modifications saved |
| **Save + Exit** | Writes the configuration to the `.json` file and returns to the Status tab. If the device UUID changed, the entire device list is reloaded automatically |

---

## Related Pages

- [Avionics Interfaces](gui-status-avionics-interfaces) — Where you select a device to configure
- [ARINC Equipment Editor](gui-equipment-editor) — Create and manage the equipment definition files linked in this configurator
- [Synchro Configurator](gui-configurator-synchro) — The equivalent wizard for Synchro devices
- [Variables & Datarefs](gui-status-vars-datarefs) — Where configured variable names appear at runtime
- [What is ARINC 429?](arinc-intro) — Background on the ARINC 429 standard
