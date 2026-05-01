# Simulator Configuration Files

Each simulator integration is driven by a **JSON configuration file** stored on disk. These files define which simulator to connect to, its network address, and the list of variables (datarefs) that Logic Block scripts can read or write.

---

## Table of Contents

1. [Overview](#1-overview)
2. [Common Top-Level Fields](#2-common-top-level-fields)
3. [Dataref Aliases](#3-dataref-aliases)
4. [X-Plane 11 / 12](#4-x-plane-11--12)
   - 4.1 [Connection](#41-connection)
   - 4.2 [Dataref Fields](#42-dataref-fields)
   - 4.3 [Complete Example](#43-complete-example)
5. [ProSim](#5-prosim)
   - 5.1 [Connection](#51-connection)
   - 5.2 [Dataref Fields](#52-dataref-fields)
   - 5.3 [Data Types](#53-data-types)
   - 5.4 [Complete Example](#54-complete-example)
6. [PSX — Precision Simulator 10](#6-psx--precision-simulator-10)
   - 6.1 [Connection](#61-connection)
   - 6.2 [Q Variables](#62-q-variables)
   - 6.3 [Complete Example](#63-complete-example)
7. [Known Limitations](#7-known-limitations)

---

## 1. Overview

Simulator configuration files are plain JSON files located inside the `sim/` sub-folder of the **Configuration Folder Path** set in [Settings](gui-settings-logs):

```
<config root>/
└── sim/
    ├── xplane11.json
    ├── prosim.json
    └── psx.json
```

The application scans this folder on startup and loads every `.json` file it finds. There is no fixed naming requirement — the file names are arbitrary.

Multiple configuration files of the **same simulator type** are supported. This is useful when, for example, a ProSim setup is split across several network nodes, or when different sets of datarefs are grouped into separate files for organisational reasons. Each file must have a distinct `name` field so the application can tell them apart:

```
<config root>/
└── sim/
    ├── prosim_mip.json       (name: "prosim_mip")
    ├── prosim_overhead.json  (name: "prosim_overhead")
    └── xplane11.json         (name: "xplane11")
```

In a Logic Block script, each simulator instance is accessed via its own `name`:

```python
self.datarefs.prosim_mip.eng_1_thrust.value
self.datarefs.prosim_overhead.some_switch.value
```

### Skipping a File Without Deleting It

Set the top-level `parse` field to `false` to instruct the application to ignore the file entirely:

```json
{
    "sim_type": "xplane11",
    "parse": false
}
```

This is useful when a simulator is temporarily not in use and you do not want the application to attempt a connection.

---

## 2. Common Top-Level Fields

These fields appear at the root level of every simulator configuration file.

| Field | Type | Required | Default | Description |
|---|---|---|---|---|
| **`sim_type`** | string | Yes | — | Identifies the simulator. Must be one of: `"xplane11"`, `"prosim"`, `"psx"` |
| **`name`** | string | No | Derived from `sim_type` | The identifier for this simulator instance. This is the attribute name used to access the simulator's datarefs in Logic Block scripts (e.g. `self.datarefs.<name>.<alias>`). Also shown as the display name in the Simulator Interface panel. Must be **unique across all loaded simulator configuration files** — including files of the same `sim_type` |
| **`parse`** | boolean | No | `true` | Set to `false` to skip loading this file without deleting it |
| **`host`** | string | Varies | See per-simulator section | IP address of the simulator host machine |
| **`port`** | integer | Varies | See per-simulator section | TCP port the simulator listens on |

---

## 3. Dataref Aliases

Inside the `"datarefs"` object, each key is a **user-chosen alias** for that variable:

```json
"datarefs": {
    "my_alias": { ... }
}
```

The alias is the second level of the access path in Logic Block scripts. The first level is the simulator's `name` field:

```python
# General pattern
value = self.datarefs.<sim_name>.<alias>.value      # read
self.datarefs.<sim_name>.<alias>.value = new_value  # write (if writable)

# Concrete example: sim name is "prosim_mip", alias is "flaps_left"
value = self.datarefs.prosim_mip.flaps_left.value
```

It is common practice to store a reference to the simulator's datarefs object for convenience:

```python
self.ps = self.datarefs.prosim_mip   # in __init__
value = self.ps.flaps_left.value     # in update
```

**Alias naming rules:**

- Must be unique within the same configuration file
- Use only letters, digits, and underscores (`_`)
- No spaces or special characters

---

## 4. X-Plane 11 / 12

**`sim_type`:** `"xplane11"`

**Platform:** Windows, Linux, macOS

### 4.1 Connection

The integration communicates with X-Plane over **UDP** using the RREF/DREF protocol. X-Plane must have UDP communication enabled (it is on by default).

**Auto-discovery (recommended):** Omit the `host` field or leave it empty. The application listens for the X-Plane multicast beacon on the local network and connects automatically when X-Plane starts.

**Static IP:** Provide a specific `host` value to lock the connection to a particular machine. This is required when there are **multiple X-Plane instances** on the same network — without a static IP, the application will issue a warning if it detects beacons from more than one machine.

> **Firewall note:** The application binds to UDP port `49707` to receive the X-Plane beacon and to a random local port for RREF/DREF traffic. Ensure that Windows Firewall (or any third-party firewall) allows this UDP traffic for the application process.

| Field | Type | Required | Default | Description |
|---|---|---|---|---|
| **`host`** | string | No | `""` (auto) | IPv4 address of the X-Plane machine, e.g. `"192.168.1.10"`. Leave empty or omit for automatic discovery |

The `port` field is **not** configured manually for X-Plane — it is negotiated automatically from the beacon packet.

### 4.2 Dataref Fields

Each entry in the `"datarefs"` object supports the following fields:

| Field | Type | Required | Default | Description |
|---|---|---|---|---|
| **`path`** | string | Yes | — | Full X-Plane dataref path, e.g. `"sim/cockpit2/radios/actuators/com1_left_frequency_hz_833"` |
| **`mode`** | string | Yes | — | Access mode: `"r"` (read only), `"w"` (write only), `"rw"` (read and write) |
| **`read_frequency_hz`** | integer | No | `1` | How often X-Plane sends updates for this dataref, in Hz. Only relevant when `mode` includes `"r"`. Higher values increase UDP traffic |
| **`write_mode`** | string | No | `"on_change"` | When to send writes to X-Plane. `"on_change"`: only when the value changes. `"force"`: send on every logic cycle regardless |

#### Array Datarefs

X-Plane array datarefs can be accessed by index using the bracket notation in the path:

```json
"path": "sim/flightmodel/engine/ENGN_N2_[0]"
```

This reads index `0` of the `ENGN_N2_` array. The index must be a non-negative integer.

### 4.3 Complete Example

```json
{
    "sim_type": "xplane11",
    "name": "xplane11",
    "parse": true,
    "datarefs": {
        "vhf_1": {
            "path": "sim/cockpit2/radios/actuators/com1_left_frequency_hz_833",
            "mode": "rw",
            "read_frequency_hz": 1,
            "write_mode": "on_change"
        },
        "roll": {
            "path": "sim/flightmodel/position/true_theta",
            "mode": "r",
            "read_frequency_hz": 100
        },
        "pitch": {
            "path": "sim/flightmodel/position/true_phi",
            "mode": "r",
            "read_frequency_hz": 100
        },
        "eng0_n2": {
            "path": "sim/flightmodel/engine/ENGN_N2_[0]",
            "mode": "r",
            "read_frequency_hz": 50
        },
        "flap_1": {
            "path": "sim/flightmodel2/controls/flap1_deploy_ratio",
            "mode": "r",
            "read_frequency_hz": 10
        },
        "flap_2": {
            "path": "sim/flightmodel2/controls/flap2_deploy_ratio",
            "mode": "r",
            "read_frequency_hz": 10
        }
    }
}
```

> **Tip:** To find valid dataref paths, use the **DataRefTool** plugin for X-Plane (available on the X-Plane.org forum). It allows you to search and inspect all datarefs live while the simulator is running.

---

## 5. ProSim

**`sim_type`:** `"prosim"`

**Platform:** Windows only

### 5.1 Connection

ProSim is accessed via the **ProSim SDK** over a local or network TCP connection. The `host` field is required and must point to the machine running ProSim.

| Field | Type | Required | Default | Description |
|---|---|---|---|---|
| **`host`** | string | Yes | — | IPv4 address of the ProSim host, e.g. `"192.168.1.103"`, or `"localhost"` if running on the same machine |

### 5.2 Dataref Fields

Each entry in the `"datarefs"` object supports the following fields:

| Field | Type | Required | Default | Description |
|---|---|---|---|---|
| **`name`** | string | Yes | — | The ProSim dataref path as listed in the ProSim dataref database, e.g. `"aircraft.engines.1.thrust"` |
| **`read_interval_ms`** | integer | Yes | — | How often the application polls this dataref from ProSim, in milliseconds |
| **`type_override`** | string | No | Auto (from database) | Forces a specific data type, overriding the type reported by the ProSim dataref database. Use this when a dataref has a special or incompatible type (e.g. `DateTime`). See [Section 5.3](#53-data-types) for valid values |
| **`length`** | integer | No | `64` | Maximum string length in characters. Only applicable when the dataref type is `STRING` (either from the database or via `type_override`) |

### 5.3 Data Types

The application automatically looks up the data type for each dataref from the internal ProSim dataref database. In most cases `type_override` is not needed. When it is needed, valid values are:

| Type | Description |
|---|---|
| `"INT32"` | 32-bit signed integer |
| `"BOOLEAN"` | Boolean (`true` / `false`) |
| `"BYTE"` | Unsigned 8-bit integer |
| `"FLOAT"` | 32-bit floating point |
| `"DOUBLE"` | 64-bit floating point |
| `"STRING"` | Text string. Use `length` to set the maximum number of characters (default 64) |

### 5.4 Complete Example

```json
{
    "sim_type": "prosim",
    "name": "prosim",
    "host": "192.168.1.103",
    "parse": true,
    "datarefs": {
        "eng_1_thrust": {
            "name": "aircraft.engines.1.thrust",
            "read_interval_ms": 100
        },
        "mip_brightness": {
            "name": "system.analog.A_MIP_BRIGHTNESS_DU_U",
            "read_interval_ms": 50
        },
        "sim_time": {
            "name": "aircraft.time",
            "read_interval_ms": 1000,
            "type_override": "STRING",
            "length": 32
        }
    }
}
```

> **Tip:** The full list of available ProSim datarefs (name, data type, read/write access) is documented in the ProSim dataref database file shipped with the application. It can be found at `<application folder>/misc/prosim-datarefs-database.json` and contains over 14,000 entries. Opening it in a text editor or JSON viewer allows searching for the dataref path you need.

---

## 6. PSX — Precision Simulator 10

**`sim_type`:** `"psx"`

**Platform:** Windows, Linux, macOS

### 6.1 Connection

PSX is connected over **TCP**. Both `host` and `port` are mandatory.

| Field | Type | Required | Default | Description |
|---|---|---|---|---|
| **`host`** | string | Yes | — | IPv4 address of the PSX server machine, e.g. `"192.168.1.50"`, or `"localhost"` if running locally |
| **`port`** | integer | Yes | — | TCP port PSX listens on. The default PSX network port is `10747` |

### 6.2 Q Variables

PSX uses a Q variable system (`Qs`, `Qh`, `Qi` families). Unlike the other simulators, **no `datarefs` section is needed** in the configuration file. The application automatically discovers and maps all Q variables the moment a connection is established.

Variables are accessible in Logic Block scripts using the simulator `name` and the PSX variable name:

```python
# Assuming the sim name is "psx"
value = self.datarefs.psx.Qs100.value        # returns a list
self.datarefs.psx.Qs100.value = [new_value]
```

The pre-populated ranges are:
- **`Qs0`** – **`Qs569`**
- **`Qh0`** – **`Qh430`**
- **`Qi0`** – **`Qi274`**

Refer to the PSX documentation for the meaning of each Q variable number.

### 6.3 Complete Example

```json
{
    "sim_type": "psx",
    "name": "psx",
    "host": "localhost",
    "port": 10747,
    "parse": true
}
```

---

## 7. Known Limitations

### No GUI Editor for Dataref Paths

At present, the application **does not provide a graphical interface for adding, removing, or editing dataref entries** within a simulator configuration file. All changes to the `"datarefs"` section must be made by editing the JSON file directly in a text editor.

Steps to edit a dataref manually:

1. Close the application, or use the **Disable** option in the [Simulator Interface](gui-status-simulator) right-click menu to stop the simulator connection.
2. Open the simulator's `.json` file from the `sim/` folder in a text editor.
3. Add, edit, or remove entries in the `"datarefs"` object.
4. Save the file.
5. Use **Reload** from the right-click menu (or restart the application) to apply the changes.

> **Note:** A more user-friendly solution for managing dataref paths directly from the GUI is currently being worked on and will be available in a future release.

### ProSim — Windows Only

The ProSim integration depends on the ProSim SDK, which is only available on Windows. On other platforms, the ProSim simulator type is silently skipped even if a configuration file for it is present.

### X-Plane — Multiple Instances on the Network

When `host` is not set and more than one X-Plane instance is broadcasting on the local network, the application will connect to whichever beacon it receives first and issue a warning in the [Messages sub-tab](gui-status-simulator#5-messages-sub-tab). Set a static `host` IP to guarantee which instance is used.

---

## Related Pages

- [Simulator Interface](gui-status-simulator) — GUI panel for monitoring simulator status and reloading configurations
- [Settings & Logs](gui-settings-logs) — Where to set the Configuration Folder Path
- [Logic Block Programming](logic-programming) — How to use `sim.datarefs` in Logic Block scripts
- [Variables & Datarefs](gui-status-vars-datarefs) — Live view of dataref values in the application
