# Logic Block Programming — Overview & Concepts

A **Logic Block** is a Python script that runs inside AES Aviologic to bridge avionics hardware with flight simulators. It reads interface variables (ARINC 429 labels, synchro angles, discrete inputs) and writes simulator datarefs, or vice versa — completely in plain Python, with no real-time or threading boilerplate required.

Each logic file runs in its own isolated context, concurrently with all other logic blocks, managed by the application's async event loop. You write the mapping logic; the framework handles scheduling, error isolation, and hot reload.

---

## Table of Contents

1. [Concept and Role](#1-concept-and-role)
2. [File Structure](#2-file-structure)
3. [Lifecycle Methods](#3-lifecycle-methods)
4. [Framework-Injected Attributes](#4-framework-injected-attributes)
5. [Related Pages](#related-pages)

---

## 1. Concept and Role

Logic Blocks solve the integration problem: avionics hardware speaks ARINC 429, synchro, or discrete signals, while flight simulators expose floating-point variables and named properties. A logic file contains the conversion logic between these two worlds.

Typical use cases:

- **Simulator → Hardware** — Read a ProSim flap position and drive a synchro indicator to the matching angle.
- **Hardware → Simulator** — Decode a VHF radio frequency from an ARINC 429 panel and write it to a ProSim dataref.
- **Hardware → Hardware** — Re-broadcast a label from one ARINC 429 device to another on a manual TX channel.
- **Computation** — Apply calibration curves, unit conversions, or lookup tables between any combination of inputs and outputs.

Because every logic file runs as an independent async task, one slow or faulted script has no impact on the others.

---

## 2. File Structure

A logic file is a plain `.py` file containing exactly one class called `Logic`:

```python
import asyncio


class Logic:
    def __init__(self):
        self.version = "v1.0.0"

    async def update(self):
        # your mapping code here
        await asyncio.sleep(0.05)   # yield to other tasks every 50 ms
```

Rules:

- The file must define a class named **`Logic`** (exact spelling, capital L).
- The framework imports the file and instantiates `Logic()` automatically.
- No module-level code outside the class is needed, but additional helper classes or constants are allowed.
- The `import asyncio` statement is required if you call `await asyncio.sleep()` inside `update`.

Files are stored in the **Logic Files folder** configured under [Settings](gui-settings-logs) and managed from the [Logic Blocks](gui-status-logic-blocks) panel.

---

## 3. Lifecycle Methods

The framework recognises three well-known method names on the `Logic` class:

### 3.1 `__init__(self)`

Called once when the file is loaded or reloaded. This is a **synchronous** method — do not use `await` here.

Use `__init__` to:

- Declare `self.version` and `self.loop_period_ms` (see [API Quick Reference](logic-reference)).
- Cache references to frequently accessed objects so `update()` does not look them up every cycle.
- Pre-compute calibration tables, lookup values, or interpolation objects.

```python
def __init__(self):
    self.version = "v1.0.0"
    # Cache the dataref namespace — avoids attribute lookup every cycle
    self.ps = self.datarefs.prosim_pedestal
    # Cache the device reference
    self.dev = self.devices["PED_arinc1"]
```

> **Important:** All framework attributes (`self.vars`, `self.datarefs`, `self.devices`, `self.sim`) are injected by the framework **before** `__init__` is called, so they are safe to access inside `__init__`.

### 3.2 `async def update(self)`

The main loop body. Called repeatedly by the framework. This is an **async** method — the `async def` declaration is mandatory.

The update cycle works as follows:

1. The framework calls `await self.logic.update()`.
2. After `update()` returns, the framework sleeps for the configured loop period (default 16 ms, or the value you set via `self.loop_period_ms`).

The common pattern in practice is to place an explicit `await asyncio.sleep()` **inside** `update()` to control the actual execution rate independently of the framework period:

```python
async def update(self):
    self.vars.rudder.value = self.ps.G_RUDDER.value
    await asyncio.sleep(0.05)   # run at ~50 ms intervals
```

This gives the most predictable timing: the logic runs, yields for 50 ms, then runs again — regardless of what other tasks are doing.

> **The `await asyncio.sleep()` call is important.** Without any yield point inside `update()`, a tight update loop can starve other async tasks in the application. Always include at least one `await` call.

### 3.3 `def close(self)`

Optional. If defined, called once when the logic file is stopped or reloaded. Use it to release resources or send a safe-state output.

```python
def close(self):
    # Drive the synchro to a known position on shutdown
    self.vars.rudder.value = 0.0
```

`close()` is a synchronous method. If it raises an exception, the error is logged but does not prevent the reload.

### 3.4 `async def setup(self)` *(optional)*

If defined, called once **before** the first `update()` call. Use it for async initialisation such as sending an initial state or performing a one-shot async operation.

```python
async def setup(self):
    await self.devices["PED_arinc1"].send_manual_list([(3, 0x00000000)])
```

---

## 4. Framework-Injected Attributes

Before `__init__` is called, the framework injects the following class-level attributes. They are available on `self` throughout the lifetime of the object:

| Attribute | Type | Description |
|---|---|---|
| `self.vars` | namespace object | All configured interface variables, keyed by equipment name. Access: `self.vars.equip_name.label_name.property` |
| `self.datarefs` | namespace object | All simulator dataref namespaces, keyed by simulator name. Access: `self.datarefs.prosim_pedestal.VARNAME.value` |
| `self.devices` | `dict[str, Device]` | All configured hardware devices, keyed by device name. Access: `self.devices["name"]` |
| `self.sim` | `dict[str, Sim]` | All configured simulator connections, keyed by simulator name. Access: `self.sim["name"].is_online` |

Each attribute is covered in detail in [Reading & Writing Data](logic-data-access).

---

## Related Pages

- [Reading & Writing Data](logic-data-access) — `self.vars`, `self.datarefs`, `self.devices`, `self.sim` in full detail
- [API Quick Reference](logic-reference) — Instance attributes, imports, print/debug, error handling
- [Examples & Patterns](logic-examples) — Five worked examples plus tips
- [Logic Blocks Panel](gui-status-logic-blocks) — Starting, stopping, reloading, and debugging logic files in the UI
- [Logic API Reference](arinc-logic-api) — Python API for ARINC 429 label objects used inside logic files
