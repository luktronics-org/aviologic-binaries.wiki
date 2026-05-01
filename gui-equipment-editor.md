# ARINC Equipment Editor

The **ARINC Equipment Editor** is a dedicated tool for creating and editing ARINC 429 equipment definition files. These files define the set of ARINC 429 labels — along with their data types, bit structures, and engineering descriptions — for a specific avionics unit (e.g. an Air Data Computer or an Inertial Reference System).

The editor can be accessed in two ways:

- **Embedded** inside the **Interfaces** tab under the ARINC sub-tab.
- **Standalone window** that can be opened independently from the main application.

Both modes use the same two-page layout.

![Equipment Editor Overview Page](images/equipment-editor-overview.png)

---

## Table of Contents

1. [How to Open the Editor](#1-how-to-open-the-editor)
2. [Overview Page](#2-overview-page)
   - 2.1 [File Browser](#21-file-browser)
   - 2.2 [Content Tree](#22-content-tree)
   - 2.3 [Search](#23-search)
   - 2.4 [Overview Buttons](#24-overview-buttons)
3. [Editor Page](#3-editor-page)
   - 3.1 [Editor Tree](#31-editor-tree)
   - 3.2 [Inline Edit Widgets](#32-inline-edit-widgets)
   - 3.3 [Colour Coding in the Editor](#33-colour-coding-in-the-editor)
   - 3.4 [Editor Buttons](#34-editor-buttons)
4. [Understanding Equipment Files](#4-understanding-equipment-files)

---

## 1. How to Open the Editor

**From the Interfaces tab (embedded):**

1. Navigate to **Interfaces › ARINC › Equipment Editor** sub-tab.

**As a standalone window:**

1. From the [Avionics Interfaces](gui-status-avionics-interfaces) panel, right-click a device and use the equipment editor option, or access it via the application menu.

---

## 2. Overview Page

Title: **"Equipment Overview"**

The overview page is the starting point. It shows all available equipment files and lets you browse their contents before deciding to edit.

---

### 2.1 File Browser

The file browser on the left lists all `.json` equipment files found in the equipment directory. Each file has an automatically computed status icon:

| Icon | Meaning |
|---|---|
| Green ✓ | File passes schema validation — safe to use |
| Red ✗ | File has structural errors — must be fixed before it can be used |

The full path to the equipment directory is shown in a read-only text box above the browser.

**Interactions:**

| Action | Result |
|---|---|
| **Single-click** a file | Selects the file and enables the Delete button |
| **Double-click** a file | Loads the file content into the Content Tree on the right. If the file has validation errors, an error message box explains what is wrong |

---

### 2.2 Content Tree

The content tree on the right shows the full contents of the double-clicked equipment file as a read-only three-column tree:

| Column | Description |
|---|---|
| **Parameter** | The key name |
| **Value** | The stored value |
| **Info** | Additional context or description |

The tree uses colour coding to make the structure easy to scan:

| Colour | Used for |
|---|---|
| Dark grey | `doc` / description text fields |
| Yellow | `data_bits`, `bcd_digits` |
| Red | `data_type` |
| Green | `channel_direction` |
| Magenta | `label` number, label dictionary header rows |
| Cyan | `name`, `pad_bits` dictionary header rows and individual pad bit entry keys |

**Expand All** and **Collapse All** buttons control the tree depth.

---

### 2.3 Search

A search group is enabled after a file has been loaded into the content tree.

![Equipment Editor Search](images/equipment-editor-search.png)

| Control | Description |
|---|---|
| **Column selector** | Choose which column to search (ALL, Parameter, Value, or Info) |
| **Match type** | Choose the matching rule: Contains, Exact, Starts With, Ends With, or Regular Expression |
| **Search input** | Type search text — matching items are highlighted in real time as you type |
| **Next** button | Cycles to the next matching item; a counter shows the current match number and total count |
| **Clear** button | Resets the search and removes all highlighting |

---

### 2.4 Overview Buttons

| Button | Description |
|---|---|
| **New** | Creates a new equipment file with a default BNR label template. The filename is automatically generated using a timestamp |
| **Edit** | Switches to the **Editor Page** for the currently loaded file. Only enabled after double-clicking a file |
| **Delete** | Deletes the selected file. A confirmation dialog appears: *"Delete file 'filename'? Yes / No"* |

---

## 3. Editor Page

Title: **"Equipment File Editor"**

The editor page shows the same equipment file as an editable tree, using inline edit controls for each value. Changes are made directly in the tree — there is no separate form.

![Equipment Editor Edit Page](images/equipment-editor-editor.png)

---

### 3.1 Editor Tree

The editor tree has the same three-column layout as the content viewer (Parameter, Value, Info). Clicking a value cell activates the appropriate inline edit widget.

---

### 3.2 Inline Edit Widgets

| Parameter / Context | Edit Control | Notes |
|---|---|---|
| Label name keys (under `labels`) | **Text input + delete button** | Inline delete (×) button removes this label entry |
| Pad bit name keys (under `pad_bits`) | **Text input + delete button** | Same as label entries |
| `labels` row (Value column) | **+ button** | Click to add a new default BNR label entry |
| `pad_bits` row (Value column) | **+ button** | Click to add a new pad bits entry |
| `data_type` | **Combo box** | Select from supported ARINC data types (BNR, BCD, DISCRETE, etc.) |
| `sdi` | **Checkbox** | Enable or disable SDI (Source/Destination Identifier) |
| `sdi_is_data` | **Checkbox** | Treat SDI bits as part of the data field |
| `data_is_signed` | **Checkbox** | Treat the data field as a signed value |
| `bits` | **Spin box** | Number of data bits |
| `bcd_digits` | **Spin box** | Number of BCD digits |
| `label` (number) | **Spin box** | ARINC 429 label number (0–377 octal) |
| String values | **Text input** | Free text |
| Float values | **Decimal spin box** | With appropriate decimal precision |

#### Pad Bits

Each label entry contains a `pad_bits` dictionary. Each entry in this dictionary defines a **named bit-level accessor** that maps a Python attribute name to one or more bits inside the 32-bit ARINC word. This allows individual bits or bit ranges — such as discrete flags, status bits, or mode codes — to be read and written by name in application logic.

When you expand a label in the editor tree and click the **+** on the `pad_bits` row, a new entry is created with two editable fields:

| Field | Edit Control | Description |
|---|---|---|
| `bits` | **Text input** | The ARINC 429 bit position(s) to expose. Use a plain number for a single bit (e.g. `"13"`) or `"HIGH:LOW"` for a multi-bit range (e.g. `"28:26"`). Valid range is **8–30** (covering SDI through SSM; LABEL and parity bits are excluded). A single-bit entry returns/accepts a `bool`; a range entry returns/accepts an `int`. |
| `description` | **Text input** | A short description of what the bit represents. |

For **DISCRETE** labels, `pad_bits` is the primary data mechanism — every meaningful bit must be named here because there is no separate numeric data field. For **BNR** and **BCD** labels, `pad_bits` can still be used to expose any bits not consumed by the data field (e.g. spare SSM bits or mode flags packed alongside numeric data).

> For full bit addressing rules, valid bit ranges, and examples see [Equipment File Format — Section 10.3: pad_bits](arinc-equipment-file-format#103-pad_bits).

---

### 3.3 Colour Coding in the Editor

The editor uses the same colour scheme as the viewer, with additional colours for editor-specific parameters:

| Colour | Used for |
|---|---|
| Magenta | `label` number, label header rows |
| Cyan | `name`, `pad_bits` dictionary header rows and individual pad bit entry keys |
| Yellow | `data_bits`, `bcd_digits` |
| Red | `data_type` |
| Green | `channel_direction` |
| Dark grey | `doc` / description |

---

### 3.4 Editor Buttons

| Button | Description |
|---|---|
| **Save** | Writes the current tree contents back to the `.json` file on disk. The button is shown as **bold** to indicate it is the primary action |
| **Exit** | Returns to the Overview page without saving. A confirmation dialog appears: *"Exit without saving? Yes / No"* |

---

## 4. Understanding Equipment Files

An equipment file is a JSON document that describes all the ARINC 429 labels used by one avionics unit. Each label entry specifies:

| Field | Description |
|---|---|
| **label** | The ARINC 429 label number (e.g. `203` for baro-corrected altitude) |
| **name** | A human-readable name for this parameter |
| **data_type** | How the 32-bit word should be decoded (BNR, BCD, DISCRETE, etc.) |
| **bits** | Number of data bits used in the word |
| **data_is_signed** | Whether the value can be negative |
| **sdi** | Whether SDI bits are used for source identification |
| **channel_direction** | Whether this label is transmitted (TX) or received (RX) |
| **pad_bits** | Named bit-level accessors into the 32-bit ARINC word; the primary data mechanism for DISCRETE labels. Each entry maps a Python attribute name to a single bit or bit range (e.g. `"13"` for a single boolean, `"28:26"` for a 3-bit integer). See [Equipment File Format — Section 10.3](arinc-equipment-file-format#103-pad_bits) |
| **doc** | A description of the parameter and its engineering unit |

Equipment files are linked to ARINC 429 channels inside the [ARINC 429 Configurator](gui-configurator-arinc429) to allow the application to decode and encode real label data.

> **Reference:** For a full explanation of ARINC 429 label types and bit structures, see the [Equipment File Format](arinc-equipment-file-format).

---

## Related Pages

- [ARINC 429 Configurator](gui-configurator-arinc429) — Where equipment files are linked to device channels
- [Avionics Interfaces](gui-status-avionics-interfaces) — Where configured ARINC devices are monitored
- [What is ARINC 429?](arinc-intro) — Background on the ARINC 429 standard
