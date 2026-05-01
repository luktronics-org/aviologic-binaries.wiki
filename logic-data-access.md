# Logic Block Programming — Reading & Writing Data

This page covers the four framework-injected attributes that give logic files access to hardware interface variables, simulator datarefs, raw device queues, and simulator connection state.

> For an introduction to the Logic Block system and the lifecycle methods, see [Overview & Concepts](logic-programming).

---

## Table of Contents

1. [Interface Variables — `self.vars`](#1-interface-variables--selfvars)
2. [Simulator Datarefs — `self.datarefs`](#2-simulator-datarefs--selfdatarefs)
   - [2.1 ProSim](#21-prosim)
   - [2.2 PSX](#22-psx)
   - [2.3 X-Plane 11 / 12](#23-x-plane-11--12)
3. [Device Access — `self.devices`](#3-device-access--selfdevices)
   - [3.1 Reading the Raw Receive Queue](#31-reading-the-raw-receive-queue)
   - [3.2 Sending on a Manual TX Channel](#32-sending-on-a-manual-tx-channel)
4. [Simulator Connection Status — `self.sim`](#4-simulator-connection-status--selfsim)
5. [Related Pages](#related-pages)

---

## 1. Interface Variables — `self.vars`

`self.vars` provides access to all configured interface variables — ARINC 429 decoded label values, synchro angles, and discrete inputs — organised by equipment name.

### Access path

```
self.vars.<equipment_name>.<label_name>.<property>
```

- `<equipment_name>` matches the name of an equipment object assigned to a device channel in the [ARINC 429 Configurator](gui-configurator-arinc429) or [Synchro Configurator](gui-configurator-synchro).
- `<label_name>` matches a named entry in the equipment's definition file.
- `<property>` is one of the properties listed below.

### Variable properties

| Property | Type | Direction | Description |
|---|---|---|---|
| `.value` | `float` | Read / Write | Engineering-unit value (e.g. degrees, feet, MHz). Writable for TX labels. |
| `.ssm` | `int` | Read | Sign/Status Matrix raw field (0–3). |
| `.ssm_str` | `str` | Read | SSM as a human-readable string (`"NCD"`, `"FW"`, `"FT"`, `"NO"`). |
| `.is_timeout` | `bool` | Read | `True` when no data has been received for the configured timeout period. Check this before using `.value` in safety-relevant logic. |
| `.packet` | `int` | Read / Write | Raw 32-bit ARINC 429 word. Write to inject an arbitrary raw word. |
| `.<bit_name>` | `bool` / `int` | Read | Named discrete bit or bit-range as defined in the equipment file. |

### Reading a value

```python
async def update(self):
    # Read a BNR altitude label from a configured ADC equipment
    altitude_ft = self.vars.adc_cpt.alt_baro.value

    # Check timeout before using the value
    if not self.vars.navcp_cpt.vor_freq.is_timeout:
        freq_hz = int(self.vars.navcp_cpt.vor_freq.value)

    await asyncio.sleep(0.05)
```

### Writing a value

For equipment configured on a **TX channel**, writing `.value` schedules the updated word for transmission on the next bus cycle:

```python
async def update(self):
    # Drive a synchro angle (radians) from a ProSim value
    self.vars.rudder.value = self.ps.G_RUDDER.value * 0.063

    await asyncio.sleep(0.05)
```

### Reading SSM and named discrete bits

```python
async def update(self):
    # Read SSM — value 2 often indicates a pressed button or special state
    if self.vars.navcp_cpt.vor_freq.ssm == 2:
        self.datarefs.prosim_pedestal.NAV1_TEST_BUTTON.value = True

    # Read a named discrete bit defined in the equipment file
    if self.vars.xpdr_r.xpdr_code_bcd.ident == True:
        self.datarefs.psx.Qh414.value = ["9"]

    await asyncio.sleep(0.05)
```

### Caching references in `__init__`

Attribute lookup on `self.vars` involves Python's `getattr` chain every access. For labels read or written on every cycle, cache the equipment object in `__init__`:

```python
def __init__(self):
    self.version = "v1.0.0"
    self._rcp = self.vars.rcp           # cache equipment object
    self._ps  = self.datarefs.prosim_pedestal

async def update(self):
    self._ps.COMM1_FREQ_STANDBY.value = int(self._rcp.vhf_1_stby.value)
    await asyncio.sleep(0.1)
```

---

## 2. Simulator Datarefs — `self.datarefs`

`self.datarefs` provides access to all simulator dataref namespaces. Each configured simulator exposes a namespace keyed by the simulator's configured name.

Only simulators that are **configured** in the application expose a namespace. Accessing a namespace for a simulator that is not configured will raise `AttributeError`.

### 2.1 ProSim

ProSim datarefs are accessed as simple properties with a `.value` attribute:

```
self.datarefs.<prosim_instance_name>.<VARNAME>.value
```

The instance name is set when configuring the ProSim connection (e.g. `prosim_pedestal`, `prosim_mip`). Variable names follow ProSim's published dataref naming convention.

```python
def __init__(self):
    self.ps = self.datarefs.prosim_pedestal   # cache namespace

async def update(self):
    # Read from ProSim
    rudder = self.ps.G_RUDDER.value           # float

    # Write to ProSim
    self.ps.COMM1_FREQ_STANDBY.value = 118300

    await asyncio.sleep(0.1)
```

ProSim variables are plain floats or integers. Writing a value sends it to ProSim on the next update if the value has changed.

### 2.2 PSX

PSX datarefs use **Q-variables** — list-typed variables that mirror the PSX memory layout:

```
self.datarefs.psx.<Qname>.value        # list — read/write
self.datarefs.psx.<Qname>.value_force  # write unconditionally
self.datarefs.psx.<Qname>.demand()     # request PSX to send current value
```

The `.value` property returns a **copy of the current list**. To write, assign a modified list back:

```python
async def update(self):
    if self.sim["psx"].is_online:
        # Read-modify-write a PSX Q-variable
        qs117 = self.datarefs.psx.Qs117.value       # get a copy
        qs117[0] = str(int(not self.vars.xpdr_r.mode_sense.alt_rptg))
        self.datarefs.psx.Qs117.value = qs117       # write back (sends only on change)

        # Write unconditionally, even if the value has not changed
        self.datarefs.psx.Qs118.value_force = [code_str]

    await asyncio.sleep(0.1)
```

`demand()` requests PSX to push the current value of a variable to the client. Use it when you need a fresh read after an external change:

```python
self.datarefs.psx.Qs117.demand()
```

> **Always guard PSX access with `self.sim["psx"].is_online`** — see [§4](#4-simulator-connection-status--selfsim). Accessing PSX datarefs when the connection is offline will not cause an exception but the write will be silently discarded.

### 2.3 X-Plane 11 / 12

X-Plane datarefs are accessed as properties with a `.value` attribute, similar to ProSim:

```
self.datarefs.xplane11.<dataref_name>.value
```

The name `xplane11` is the default instance name; it is the same for X-Plane 12. The `<dataref_name>` is the alias you assigned to each dataref in the X-Plane simulator configuration screen — **only datarefs that you have explicitly configured are available**.

```python
def __init__(self):
    self.xp = self.datarefs.xplane11

async def update(self):
    # Read an X-Plane dataref
    roll_deg = self.xp.roll.value

    # Write an X-Plane dataref
    self.xp.gear_status.value = 1.0

    await asyncio.sleep(0.05)
```

Writing to a dataref sends the new value to X-Plane if it differs from the last written value.

---

## 3. Device Access — `self.devices`

`self.devices` is a dictionary of all configured hardware devices, keyed by device name as set in the device configuration.

```python
device = self.devices["PED_arinc1"]
```

### 3.1 Reading the Raw Receive Queue

Each ARINC 429 RX channel maintains an internal receive queue. This queue holds the raw 32-bit words received since the last time it was drained, allowing you to process every received word rather than just the most recent one.

```python
device = self.devices["PED_arinc1"]
rx_queue = device._rx_chnl[1]._label_queue   # channel index 1
```

The queue is a `collections.deque` of `(raw_word, timestamp_ms)` tuples with a maximum capacity of 2 048 entries. Older entries are discarded when the queue is full.

Typical drain pattern:

```python
async def update(self):
    rx_queue = self.dev._rx_chnl[1]._label_queue
    while rx_queue:
        raw_word, timestamp_ms = rx_queue.popleft()
        label_id = raw_word & 0xFF               # octal label in binary
        data     = (raw_word >> 8) & 0x7FFFFF    # 23 data bits
        ssm      = (raw_word >> 29) & 0x3        # SSM field
        # ... process raw_word ...

    await asyncio.sleep(0.05)
```

> Most use cases are better served by `self.vars` which handles decoding automatically. The raw queue is useful when you need custom label parsing, access to labels not defined in an equipment file, or sub-word bit manipulation that the equipment file does not cover.

For ARINC 429 label decoding utilities, see [Logic API Reference](arinc-logic-api).

### 3.2 Sending on a Manual TX Channel

A device channel configured in **Manual TX** mode can transmit arbitrary raw ARINC 429 words under logic file control. Two methods are available:

#### `send_manual_list_fast` — UDP, non-blocking

Sends a list of `(channel, raw_word)` pairs over UDP. Returns immediately without waiting for acknowledgement. Use for high-rate, best-effort transmission where occasional packet loss is acceptable.

```python
def __init__(self):
    self.dev = self.devices["PED_arinc1"]

async def update(self):
    label = ArincLabel.Base.pack_dec(184, 0, 0, 0x00FFFFFF)
    self.dev.send_manual_list_fast([(3, label)])
    await asyncio.sleep(0.05)
```

`channel` is the zero-based channel index as configured in the device.

#### `send_manual_list` — TCP, acknowledged

Sends the same list over TCP and waits for the device to acknowledge receipt. Must be awaited. Use when reliable delivery is required.

```python
async def update(self):
    label = ArincLabel.Base.pack_dec(184, 0, 0, 0x00FFFFFF)
    await self.dev.send_manual_list([(3, label)])
    await asyncio.sleep(0.05)
```

Both methods accept the same `list[tuple[int, int]]` format: a list of `(channel_index, raw_32bit_word)` tuples.

---

## 4. Simulator Connection Status — `self.sim`

`self.sim` is a dictionary of simulator connection objects, keyed by simulator name.

```python
sim_obj = self.sim["psx"]
sim_obj.is_online   # bool — True when the simulator is connected and ONLINE
```

Use `is_online` to guard writes to simulators that may not be connected at startup or that drop offline during a session:

```python
async def update(self):
    if self.sim["psx"].is_online:
        qs117 = self.datarefs.psx.Qs117.value
        qs117[3] = self._mode_lookup[self.vars.xpdr_r.mode_sense.sense_lvl]
        self.datarefs.psx.Qs117.value = qs117

    await asyncio.sleep(0.1)
```

Without the guard, writes are silently discarded when the simulator is offline. The guard is especially important for PSX, which uses a stateful Q-variable protocol where missed writes can leave variables in a stale state.

---

## Related Pages

- [Overview & Concepts](logic-programming) — File structure, lifecycle methods, framework architecture
- [API Quick Reference](logic-reference) — Instance attributes, Python imports, debug output, error handling
- [Examples & Patterns](logic-examples) — Worked examples combining vars, datarefs, and device access
- [Logic API Reference](arinc-logic-api) — ARINC 429 label encoding and decoding utilities
- [Equipment File Format](arinc-equipment-file-format) — How label names and properties are defined in equipment files
