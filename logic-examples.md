# Logic Block Programming — Examples & Patterns

This page contains five complete, self-contained logic file examples covering the most common integration scenarios, followed by a set of practical tips and patterns.

> For the underlying concepts, see [Overview & Concepts](logic-programming).
> For property and method references, see [Reading & Writing Data](logic-data-access) and [API Quick Reference](logic-reference).

---

## Table of Contents

1. [Example 1 — Synchro Driven by ProSim (Rudder Indicator)](#example-1--synchro-driven-by-prosim-rudder-indicator)
2. [Example 2 — ARINC 429 RX Decoded to ProSim (NAV Frequency)](#example-2--arinc-429-rx-decoded-to-prosim-nav-frequency)
3. [Example 3 — Sending Raw ARINC 429 on a Manual TX Channel](#example-3--sending-raw-arinc-429-on-a-manual-tx-channel)
4. [Example 4 — PSX Q-Variable with Connection Guard](#example-4--psx-q-variable-with-connection-guard)
5. [Example 5 — Draining the Raw Receive Queue](#example-5--draining-the-raw-receive-queue)
6. [Tips and Patterns](#6-tips-and-patterns)
7. [Related Pages](#related-pages)

---

## Example 1 — Synchro Driven by ProSim (Rudder Indicator)

**Scenario:** A synchro rudder indicator receives its angle from the ProSim pedestal connection. The ProSim G_RUDDER variable spans −15 to +15; the synchro range is −0.97 to +0.95 (radians). The logic applies a linear mapping and clamps the input.

```python
import asyncio


class Logic:
    RUDDER_MIN = -0.97
    RUDDER_MAX =  0.95
    INPUT_MIN  = -15.0
    INPUT_MAX  =  15.0

    def __init__(self):
        self.version = "v1.0.0"
        self.ps = self.datarefs.prosim_pedestal   # cache for fast access

    async def update(self):
        try:
            rudder = self.ps.G_RUDDER.value

            # Clamp input to expected range
            if rudder > self.INPUT_MAX:
                rudder = self.INPUT_MAX
            elif rudder < self.INPUT_MIN:
                rudder = self.INPUT_MIN

            # Linear mapping from input range to synchro range
            self.vars.rudder.value = (
                self.RUDDER_MIN
                + (rudder - self.INPUT_MIN)
                / (self.INPUT_MAX - self.INPUT_MIN)
                * (self.RUDDER_MAX - self.RUDDER_MIN)
            )
        except Exception as e:
            print("Error in update:", e)

        await asyncio.sleep(0.05)
```

**Key points:**
- Constants declared at class level keep `__init__` clean.
- The ProSim namespace is cached in `__init__` so `update()` does not re-resolve it every 50 ms.
- `try/except` ensures a ProSim dropout does not crash the script.

---

## Example 2 — ARINC 429 RX Decoded to ProSim (NAV Frequency)

**Scenario:** An OEM NAV control panel sends the VOR standby frequency on label 034 (octal). The equipment file decodes it as a BCD value in Hz. The logic writes it to ProSim's `NAV1_FREQ_STANDBY` variable.

```python
import asyncio


class Logic:
    def __init__(self):
        self.version = "v1.0.0"
        self.navcp = self.vars.navcp_cpt          # equipment object
        self.ps    = self.datarefs.prosim_pedestal

    async def update(self):
        try:
            # Check for timeout before using the value
            if not self.navcp.vor_freq.is_timeout:
                # Equipment file decodes the BCD label to a frequency in Hz
                freq_hz = int(self.navcp.vor_freq.value)
                self.ps.NAV1_FREQ_STANDBY.value = freq_hz

            # SSM == 2 signals the TEST button on this panel
            self.ps.NAV1_TEST_BUTTON.value = (self.navcp.vor_freq.ssm == 2)

        except Exception as e:
            print("Error in update:", e)

        await asyncio.sleep(0.1)
```

**Key points:**
- `.is_timeout` is checked before using `.value` — if the panel is powered off, the last received value is stale.
- `.ssm` carries discrete button state encoded by the panel manufacturer — consult the equipment documentation for the panel you are integrating.

---

## Example 3 — Sending Raw ARINC 429 on a Manual TX Channel

**Scenario:** The application must broadcast a sequence of raw ARINC 429 words on a manual TX channel. The label ID cycles through all 256 values at 50 ms intervals for testing purposes.

```python
import asyncio
from resources.libs.arinc_lib.arinc_lib import ArincLabel

DEVICE_NAME = "PED_arinc1"
TX_CHANNEL  = 3


class Logic:
    def __init__(self):
        self.version  = "v1.0.0"
        self.dev      = self.devices[DEVICE_NAME]   # cache device reference
        self.label_id = 0
        self.cycle    = 0

    async def update(self):
        # Build the raw 32-bit word using the ARINC label utility
        word = ArincLabel.Base.pack_dec(self.label_id, 0, 0, 0x00FFFFFF)
        word |= ArincLabel.Base._parity(word) << ArincLabel.Base.PACKET_PARITY_POS

        # Send using UDP fast method — non-blocking, fire-and-forget
        self.dev.send_manual_list_fast([(TX_CHANNEL, word)])

        # Advance label ID every 3 cycles (~150 ms)
        self.cycle += 1
        if self.cycle % 3 == 0:
            self.label_id = (self.label_id + 1) % 256
            print("Current label:", self.label_id)   # visible only in debug mode

        await asyncio.sleep(0.05)
```

**Key points:**
- `send_manual_list_fast` returns immediately — suitable for real-time, high-rate TX where occasional loss is acceptable.
- To guarantee delivery, replace with `await self.dev.send_manual_list([(TX_CHANNEL, word)])`.
- `print()` is left in — it is silently suppressed in normal mode and appears in the Messages panel only when debug mode is enabled.
- See [Logic API Reference](arinc-logic-api) for `ArincLabel.Base` packing utilities.

---

## Example 4 — PSX Q-Variable with Connection Guard

**Scenario:** A transponder panel sends its mode code to PSX via Q-variable `Qs117`. The logic must guard against PSX being offline and handle the list-typed Q-variable correctly.

```python
import asyncio


MODE_LOOKUP = {0: "1", 1: "2", 2: "3"}   # sense_lvl → PSX mode string


class Logic:
    def __init__(self):
        self.version        = "v1.0.0"
        self.xpdr           = self.vars.xpdr_r       # equipment object
        self.psx            = self.datarefs.psx       # PSX dataref namespace
        self.sense_lvl_prev = -1                      # change-detection state
        self.ident_prev     = False

    async def update(self):
        if not self.sim["psx"].is_online:
            await asyncio.sleep(0.1)
            return

        try:
            # Read-modify-write pattern for PSX Q-variables
            qs117 = self.psx.Qs117.value                # returns a list copy

            # Update altitude reporting bit
            qs117[0] = str(int(not self.xpdr.mode_sense.alt_rptg))

            # Update mode only when it changes
            sense = self.xpdr.mode_sense.sense_lvl
            if sense != self.sense_lvl_prev:
                qs117[3] = MODE_LOOKUP.get(sense, "1")
                self.sense_lvl_prev = sense

            self.psx.Qs117.value = qs117                # write back

            # Handle momentary IDENT button — send on press, release on next cycle
            ident_now = self.xpdr.xpdr_code_bcd.ident
            if ident_now and not self.ident_prev:
                self.psx.Qh414.value = ["9"]            # IDENT press
            elif not ident_now and self.ident_prev:
                self.psx.Qh414.value = ["-1"]           # IDENT release
            self.ident_prev = ident_now

        except Exception as e:
            print("Error in update:", e)

        await asyncio.sleep(0.1)

    def close(self):
        # Release the IDENT button to a safe state on stop
        if self.sim["psx"].is_online:
            self.psx.Qh414.value = ["-1"]
```

**Key points:**
- The `is_online` guard short-circuits the entire update when PSX is offline and returns after a normal sleep (not immediately), keeping the cycle timing stable.
- The read-modify-write pattern (`qs117 = .value; ...; .value = qs117`) is required for PSX list variables — you cannot assign to individual list positions through the proxy.
- Edge detection (`ident_prev`) implements momentary button behaviour correctly.
- `close()` drives a safe state when the script stops.

---

## Example 5 — Draining the Raw Receive Queue

**Scenario:** An avionics unit sends two labels with the same label ID but different SDI fields that encode different data. The equipment file cannot model this non-standard behaviour, so the raw receive queue is used to parse each word manually.

```python
import asyncio
from resources.libs.arinc_lib.arinc_lib import ArincLabel

DEVICE_NAME = "PED_arinc2"
RX_CHANNEL  = 1
HF_LABEL_ID = 0x60    # octal 140 in binary


class Logic:
    def __init__(self):
        self.version   = "v1.0.0"
        self.rx_queue  = self.devices[DEVICE_NAME]._rx_chnl[RX_CHANNEL]._label_queue
        self.hf_left   = ArincLabel.BCD()             # working label objects
        self.hf_right  = ArincLabel.BCD()

    async def update(self):
        # Drain everything received since the last cycle
        while self.rx_queue:
            raw_word, _timestamp_ms = self.rx_queue.popleft()

            label_id = raw_word & 0xFF
            if label_id != HF_LABEL_ID:
                continue

            sdi = (raw_word >> 8) & 0x3               # bits 9-10

            if sdi == 1:
                self.hf_left.packet = raw_word        # SDI=1 → left HF channel
            elif sdi == 2:
                self.hf_right.packet = raw_word       # SDI=2 → right HF channel

        try:
            self.datarefs.prosim_pedestal.HF1_FREQ_ACTIVE.value = int(self.hf_left.value)
            self.datarefs.prosim_pedestal.HF2_FREQ_ACTIVE.value = int(self.hf_right.value)
        except Exception as e:
            print("Error writing HF freqs:", e)

        await asyncio.sleep(0.05)
```

**Key points:**
- The queue holds `(raw_word, timestamp_ms)` tuples. `timestamp_ms` is the millisecond timestamp of reception; it is available if you need to detect data age.
- The queue is shared with the framework — always use `popleft()` so each word is consumed exactly once.
- Assigning a raw 32-bit word to `.packet` on an `ArincLabel` object lets you use its `.value`, `.ssm`, etc. properties for decoding without writing manual bit-shift code.

---

## 6. Tips and Patterns

### Cache attribute references in `__init__`

Every access to `self.vars.equip_name.label_name` resolves through Python's attribute chain. In an `update()` that runs 20 times per second, this is fast enough not to matter — but for hot loops or when accessing many labels, caching the parent object saves repeated lookups:

```python
def __init__(self):
    self._rcp = self.vars.rcp                    # cache equipment object
    self._ps  = self.datarefs.prosim_pedestal    # cache dataref namespace
```

### Guard stale values with `is_timeout`

Equipment on ARINC 429 RX channels has a configurable receive timeout. When no data arrives within the timeout window, `is_timeout` becomes `True` and `.value` holds the last received value. Always check before using in safety-relevant paths:

```python
if not self.vars.adc.alt_baro.is_timeout:
    altitude = self.vars.adc.alt_baro.value
```

### Implement momentary buttons with edge detection

A single `bool` state variable detects press and release edges, preventing the button action from repeating every cycle:

```python
def __init__(self):
    self._btn_prev = False

async def update(self):
    btn_now = self.vars.panel.test_button.ssm == 2
    if btn_now and not self._btn_prev:
        # rising edge — button pressed
        self.datarefs.prosim_pedestal.TEST_BTN_PRESS.value = 1
    elif not btn_now and self._btn_prev:
        # falling edge — button released
        self.datarefs.prosim_pedestal.TEST_BTN_PRESS.value = 0
    self._btn_prev = btn_now

    await asyncio.sleep(0.05)
```

### Detect value changes to minimise writes

Some simulators (PSX, X-Plane) only transmit when the value changes, but writing the same value repeatedly can still cause unnecessary network traffic. Cache the last written value and skip writes when unchanged:

```python
def __init__(self):
    self._freq_prev = -1

async def update(self):
    freq = int(self.vars.navcp_cpt.vor_freq.value)
    if freq != self._freq_prev:
        self.datarefs.prosim_pedestal.NAV1_FREQ_STANDBY.value = freq
        self._freq_prev = freq

    await asyncio.sleep(0.1)
```

### Use `self.vars` as a shared namespace

All logic files share the same `self.vars` namespace. One file can write a variable and another can read it. This lets you split complex logic across multiple files without duplicating hardware access:

- `rudder_rx.py` — reads the hardware synchro angle and writes `self.vars.rudder_shared.angle`
- `rudder_display.py` — reads `self.vars.rudder_shared.angle` and applies a display calibration

This works because `self.vars` is the same object in every logic file.

### Keep `update()` short

A single `update()` call should complete well within its loop period. If you need to do expensive computation, spread it across multiple cycles using a counter:

```python
async def update(self):
    self._cycle += 1

    if self._cycle % 10 == 0:       # run expensive work every 10 cycles
        self._cached_result = self._expensive_compute()

    self.vars.output.value = self._cached_result
    await asyncio.sleep(0.016)
```

---

## Related Pages

- [Overview & Concepts](logic-programming) — File structure and lifecycle methods
- [Reading & Writing Data](logic-data-access) — Full property and method reference
- [API Quick Reference](logic-reference) — Instance attributes, imports, debug output
- [Logic API Reference](arinc-logic-api) — ARINC 429 label encoding/decoding (`ArincLabel`)
- [Logic Blocks Panel](gui-status-logic-blocks) — UI management of logic files
