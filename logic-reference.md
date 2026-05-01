# Logic Block Programming — API Quick Reference

This page is a concise reference for the framework-level features available in every logic file: recognised instance attributes, Python import paths, debug output behaviour, and error handling.

> For data access (`self.vars`, `self.datarefs`, `self.devices`, `self.sim`), see [Reading & Writing Data](logic-data-access).
> For worked examples, see [Examples & Patterns](logic-examples).

---

## Table of Contents

1. [Recognised Instance Attributes](#1-recognised-instance-attributes)
2. [Python Imports](#2-python-imports)
3. [Print and Debug Output](#3-print-and-debug-output)
4. [Error Handling](#4-error-handling)
5. [Related Pages](#related-pages)

---

## 1. Recognised Instance Attributes

The following attributes are read by the framework **after** `__init__` returns. Declare them as instance variables (`self.X = ...`) inside `__init__` to activate the behaviour.

### `self.version`

```python
self.version = "v1.0.0"   # type: str
```

A string that the framework reads and displays in the **Version** column of the [Logic Blocks](gui-status-logic-blocks) panel. It has no effect on execution. Use it to identify the active version of a script at a glance without opening the file.

Any string format is accepted. Common convention: `"v1.0.0"`, `"v2.3-beta"`.

### `self.loop_period_ms`

```python
self.loop_period_ms = 50.0   # type: float, unit: milliseconds
```

Overrides the default post-update sleep inserted by the framework after each `update()` call. The default is **16 ms** (≈ 60 Hz).

This controls the *framework* sleep — the sleep that happens after `update()` returns. If `update()` also contains an internal `await asyncio.sleep()`, the total cycle time is the sum of both:

```
total_cycle ≈ update_execution_time + internal_sleep + loop_period_ms
```

To rely entirely on the sleep inside `update()` for rate control, set `loop_period_ms = 0`:

```python
def __init__(self):
    self.loop_period_ms = 0.0   # disable framework sleep; update() controls its own rate
```

The most common pattern in practice is to place `await asyncio.sleep(seconds)` at the end of `update()` and leave `loop_period_ms` at its default value.

---

## 2. Python Imports

### Standard library

All Python standard library modules are available:

```python
import asyncio
import math
import time
import collections
```

`asyncio` is needed for `await asyncio.sleep()` inside `update()`.

### Third-party packages

Third-party packages installed in the application's Python environment are available. For example, `scipy` is bundled and can be used for interpolation:

```python
from scipy.interpolate import interp1d
```

### ARINC 429 library

The application's ARINC 429 library is available at the following import path:

```python
from resources.libs.arinc_lib.arinc_lib import ArincLabel
```

`ArincLabel` provides packing and parsing utilities for raw 32-bit ARINC 429 words. It is used when sending words on Manual TX channels or reading from the raw receive queue.

See [Logic API Reference](arinc-logic-api) for the full `ArincLabel` API.

---

## 3. Print and Debug Output

The framework **intercepts** the built-in `print()` function inside logic files. Its behaviour depends on whether debug mode is active for that file:

| Debug mode | `print()` behaviour |
|---|---|
| **Enabled** | Output appears in the **Messages** area of the [Logic Blocks](gui-status-logic-blocks) panel and in the application's stdout. |
| **Disabled** | `print()` is a no-op — output is silently discarded. |

Debug mode is toggled per file using `Ctrl+D` or the right-click context menu in the Logic Blocks panel.

### Recommended print usage

```python
async def update(self):
    try:
        result = self.vars.navcp_cpt.vor_freq.value
    except Exception as e:
        print("Error reading VOR frequency:", e)

    # Throttled diagnostic print — avoids flooding the Messages area
    self.cycle += 1
    if self.cycle % 20 == 0:
        print("VOR:", result)

    await asyncio.sleep(0.05)
```

> Because `print()` is a no-op in normal mode, you can leave diagnostic `print()` calls in production logic files without any performance impact. They activate only when you explicitly enable debug mode for that file.

---

## 4. Error Handling

### Framework isolation

If an unhandled exception propagates out of `update()`, the framework catches it, moves the logic file to **Error** state, cancels the loop task, and displays the full traceback in the Messages area. The file stays in Error state until manually reloaded.

Other logic files continue running unaffected.

### Best practices

**Wrap external data access in try/except.** Simulator connections and hardware links may drop at any time. Accessing a variable from an offline source will not raise an exception in most cases, but values may be stale or zero:

```python
async def update(self):
    try:
        self.vars.rudder.value = self.ps.G_RUDDER.value * 0.063
    except Exception as e:
        print("Error in update:", e)
    await asyncio.sleep(0.1)
```

**Use `self.sim["name"].is_online` before writing to simulators.** For PSX in particular, this prevents accumulating stale state in Q-variables when the simulator is offline — see [Reading & Writing Data § 4](logic-data-access#4-simulator-connection-status--selfsim).

**Do not catch `asyncio.CancelledError`.** The framework cancels the loop task when the file is stopped or reloaded. If your `update()` catches `CancelledError` (or a bare `except Exception` that includes it in Python ≤ 3.7), the cancel will be suppressed and the file will hang:

```python
# WRONG — traps CancelledError in Python <= 3.7
try:
    await asyncio.sleep(0.1)
except Exception:
    pass

# CORRECT — only catch what you expect
try:
    await asyncio.sleep(0.1)
except asyncio.CancelledError:
    raise   # always re-raise
except Exception as e:
    print("Unexpected error:", e)
```

In Python 3.8+ `CancelledError` is a subclass of `BaseException` rather than `Exception`, so a plain `except Exception` will not catch it. For code that must be compatible with both, always re-raise `CancelledError` explicitly.

---

## Related Pages

- [Overview & Concepts](logic-programming) — File structure and lifecycle methods
- [Reading & Writing Data](logic-data-access) — `self.vars`, `self.datarefs`, `self.devices`, `self.sim`
- [Examples & Patterns](logic-examples) — Complete worked examples
- [Logic API Reference](arinc-logic-api) — ARINC 429 label utilities (`ArincLabel`)
- [Logic Blocks Panel](gui-status-logic-blocks) — UI: start, stop, reload, debug mode toggle
