> **Who this reference is for:** writers of **logic files** who send or receive ARINC 708 frames (weather radar, terrain) with an ARI-10 ARINC card.

# ARINC 708 — Logic API Reference

An ARI-10 card with an ARINC 708 module sends and receives ARINC 708 frames: the display data bus of a weather radar or of a terrain display. A logic file sets the channel up, then sends frames (for example weather, made live from simulator data) or reads the frames the card receives.

**Requirements**

- An **ARI-10** card with firmware **v1.0.0** or later. An A429_8 card has no ARINC 708.
- An ARINC 708 module in slot 2, 3 or 4. The channel number is the slot number.
- The card is **READY** (connected). The card forgets the ARINC 708 set-up when the connection ends: set the channel up again after a reconnect.

---

## Table of Contents

1. [Imports](#1-imports)
2. [Frames](#2-frames)
3. [Sending frames live (FIFO modes)](#3-sending-frames-live-fifo-modes)
4. [Sending a sweep (sweep modes)](#4-sending-a-sweep-sweep-modes)
5. [Receiving frames](#5-receiving-frames)
6. [Line polarity](#6-line-polarity)
7. [Errors and waiting](#7-errors-and-waiting)
8. [Method reference](#8-method-reference)

---

## 1. Imports

```python
from resources.libs.arinc_lib import arinc_lib

A708Mode = arinc_lib.A708Mode        # channel modes
Polarity = arinc_lib.Polarity        # NORMAL, INVERTED, AUTO
af = arinc_lib.a708_frame            # frame builder: A708Header, A708Frame, ...
```

The device is in `self.devices`, by its name in the device configuration:

```python
dev = self.devices["ARI10_1"]
dev.a708_channels()   # {"tx": [4], "rx": [4]}: the ARINC 708 channels of the card
```

---

## 2. Frames

A frame is 1600 bits: 200 bytes. The card adds the word syncs and the null between frames. Build a frame with `af.A708Frame`: a header and 512 range bins of 3 bits.

```python
header = af.A708Header(mode=1, range_nm=80, tilt_deg=0.0, gain_db=0, scan_deg=-12.3)
bins = [0] * 512                       # 0 black, 1 green, 2 yellow, 3 red, 4 magenta
bins[200:220] = [3] * 20               # a red cell
frame = af.A708Frame(header=header, bins=bins)
dev.a708_send_frame(4, frame)          # an A708Frame, or its 200 bytes
```

| `A708Header` field | Meaning |
|---|---|
| `label` | 0o55 (weather radar data word) |
| `mode` | 1 WEATHER, 2 MAP, 3 WINDSHEAR_HAZARD (also the EGPWS terrain), 4 TEST, ... |
| `range_nm` | 5 to 315 in steps of 5, or 320. Use the range the display selects |
| `tilt_deg`, `gain_db` | Antenna tilt (-16 to +15.75), gain below calibrated (0 to 63) |
| `scan_deg` | Scan angle of the radial (0.0879° steps) |
| `flags` | Set of the one-bit fields by name, for example `{"stabilization"}` |

Ready-made patterns for tests: `af.weather(scan_deg, range_nm)`, `af.terrain(scan_deg)` (the format of a real EGPWS), `af.radar_test_pattern(scan_deg)`, and `af.sweep_frames(angles, header, pattern)` with `af.sweep_angles()` (-90° to +90° in the EGPWS step of 0.3516°).

---

## 3. Sending frames live (FIFO modes)

In a FIFO mode the logic file sends the frames and the card sends one per **interval** (frame start to frame start). For live weather, make one radial per interval and send it.

| Mode | When no frame is waiting |
|---|---|
| `FIFO_NULL` | The line stays at null (no frame) |
| `FIFO_REPEAT` | The card sends the last frame again |

```python
class Logic:
    def setup(self):
        self.dev = self.devices["ARI10_1"]
        self.dev.a708_setup(4, A708Mode.FIFO_NULL, interval_us=6500)
        self.dev.a708_enable(4)
        self.angles = af.sweep_angles()
        self.n = 0

    def update(self):                  # loop period about 6.5 ms
        angle = self.angles[self.n % len(self.angles)]
        header = af.A708Header(mode=1, range_nm=80, scan_deg=angle)
        bins = af.weather(angle, 80)   # or bins made from simulator data
        self.dev.a708_send_frame(4, af.A708Frame(header=header, bins=bins))
        self.n += 1
```

`a708_send_frame()` does not wait. The device worker keeps a few frames queued on the card (about 8 intervals) and sends the rest when there is space. When a logic file sends faster than the interval, the host keeps the newest 64 frames and drops the oldest. `dev.a708_stats(4)` shows the frames sent, refused by the card, waiting and dropped on the host, and the card's queue level.

---

## 4. Sending a sweep (sweep modes)

In a sweep mode the card keeps the frames and sends them itself, again and again: `SWEEP_WRAP` from the first to the last, `SWEEP_BOUNCE` forward and back (as a radar antenna). Load all the frames, then enable.

```python
frames = af.sweep_frames(af.sweep_angles()[:512], af.A708Header(mode=1, range_nm=40), "weather")
dev.a708_setup(4, A708Mode.SWEEP_BOUNCE, interval_us=6500, sweep_frames=len(frames))
dev.a708_load_sweep(4, frames)         # waits until the card has all of them
dev.a708_enable(4)
```

A sweep holds at most 512 frames. To change the picture, load the frames again: a frame replaced while the sweep runs is sent at its next turn.

---

## 5. Receiving frames

```python
def setup(self):
    self.dev = self.devices["ARI10_1"]
    self.dev.a708_setup(4, A708Mode.RX_NORMAL)
    self.dev.a708_enable(4, direction="RX")
    self.reader = self.dev.get_a708_rx_reader(4)

def update(self):
    while True:
        try:
            rx = self.reader.popleft()
        except IndexError:
            break
        frame = af.A708Frame.from_bytes(rx.frame)
        print(rx.seq, frame.header.scan_deg, frame.bins[:8])
```

| Mode | Frames to the logic file |
|---|---|
| `RX_NORMAL` | The frames without an error. The card counts the others (Status tab) |
| `RX_ALL` | Every frame. `rx.has_error`, `rx.error_name` and `rx.error_bit` mark a frame with an error; `rx.complete` is true when all 1600 bits are there |

Each received frame (`A708RxFrame`) has `channel`, `seq` (counts from 0 after the enable; a gap is a frame lost on the network), `timestamp` (first edge, in microseconds, use differences only), `inverted` (polarity AUTO) and `frame` (200 bytes). Keep one reader; each reader has its own position. A reader that falls 512 frames behind skips the oldest (`reader.skipped`).

---

## 6. Line polarity

Swapped A and B wires are a common wiring error. The card can read or send a channel as if the wires were swapped:

```python
dev.a708_polarity(4, Polarity.INVERTED)                   # TX
dev.a708_polarity(4, Polarity.AUTO, direction="RX")       # RX: from the start sync of each frame
```

`AUTO` is for an ARINC 708 RX channel only. The polarity goes back to `NORMAL` when the connection ends.

---

## 7. Errors and waiting

The commands (`a708_setup`, `a708_enable`, `a708_polarity`, `a708_load_sweep`) wait for the card's answer:

- the card refuses: the method raises the driver's protocol exception; `e.code_name` names the reason, for example `ARINC708_ERR_INTERVAL_OUT_OF_RANGE (73)` or `ARINC_ERR_CHNL_KIND_MISMATCH (72)` (the channel has no ARINC 708 module);
- the card is not READY: the method raises `A708NotConnected`;
- no answer in `timeout` seconds: `TimeoutError`.

With `wait=False` a command returns a `concurrent.futures.Future` at once. In an `async def update()`:

```python
await asyncio.wrap_future(self.dev.a708_setup(4, A708Mode.FIFO_NULL, wait=False))
```

---

## 8. Method reference

| Method | Does |
|---|---|
| `a708_channels()` | The ARINC 708 channel numbers of the card: `{"tx": [...], "rx": [...]}` |
| `a708_setup(channel, mode, interval_us=6500, sweep_frames=0)` | Sets the mode. A TX mode sets up the TX channel, an RX mode the RX channel. The channel is disabled after a set-up |
| `a708_enable(channel, enable=True, direction="TX")` | Starts or stops a set-up channel |
| `a708_send_frame(channel, frame)` | Queues one frame for a FIFO channel. Does not wait |
| `a708_load_sweep(channel, frames)` | Loads the frames of a sweep mode, frame 0 first |
| `a708_polarity(channel, polarity, direction="TX")` | Line polarity |
| `a708_stats(channel)` | TX: mode, enabled, sent, refused, host queue, host dropped, card queue level |
| `get_a708_rx_reader(channel)` | A reader of the received frames, from the next one |

---

## Related Pages

- [Logic file reference](logic-reference) — what a logic file can use
- [Logic API Reference](arinc-logic-api) — ARINC 429 labels
- [Boards](boards) — a card's Details tab and log
