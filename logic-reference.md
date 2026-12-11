# Logic file reference

Everything a logic file can use, on one page. For a first file see
[Your first logic file](logic-first-file); for complete examples, the
[cookbook](logic-cookbook).

## The file

```python
class Logic:
    version = "v1.0.0"      # optional: shown on the file's card
    loop_period_ms = 20     # optional: the pause after each update (default 16)

    def __init__(self):     # once, when the file is loaded
        ...

    async def setup(self):  # optional: once, before the first update
        ...

    async def update(self): # required: again and again
        ...

    def close(self):        # optional: when the file is stopped or reloaded
        ...
```

- The class must be called `Logic`; `update` must be `async def`.
- Each file runs on its own, on its own thread: a slow file does not slow the others.
- `self.vars`, `self.sim`, `self.ports` and `self.datarefs` can be used in `__init__` already.
- `print(...)` shows in the file's **Output** when **Debug prints** is on.
- Any Python module can be imported (`math`, `time`…). The ARINC helpers: `from resources.libs.arinc_lib.arinc_lib import ArincLabel`.
- An error stops the file (**ERROR**), marked on its line. Fix it and **Save + Reload**.

## `self.vars`: your boards

Each name is what you called it on the board: a unit on an ARINC port, or a
synchro function.

### ARINC unit and label

| | |
|---|---|
| `self.vars.adc.enable = False` | The whole unit stops sending (or receiving). `True` again to resume. |
| `self.vars.adc.cas.value` | The label's value, in engineering units (kt, ft, degrees…). Set it to send. |
| `self.vars.adc.cas.ssm` | Its SSM, 0 to 3. BNR: `3` Normal Operation, `0` Failure Warning, `1` No Computed Data, `2` Functional Test. |
| `self.vars.adc.cas.sdi` | Its SDI, 0 to 3. |
| `self.vars.adc.cas.enable` | This label only: `False` stops it. |
| `self.vars.adc.cas.is_timeout` | Received labels: `True` when it stopped coming. |
| `self.vars.adc.adc_disc1.<pad bit>` | A pad bit (named in the [Equipment Editor](equipment-editor#pad-bits)): read or set by its name. |
| `self.vars.adc.cas.packet` | The whole 32-bit word. |

Values outside the label's range are clamped to it, and rounded to its resolution.

### Synchro function

| | |
|---|---|
| `self.vars.compass.value` | Output: the angle in **radians** (synchro, resolver), volts (analog), −1…1 (RVDT), 0…60 (tachometer). Clamped to its range. |
| `self.vars.compass.enable` | Output on (`True`) or off (`False`). |
| `self.vars.hdg_knob.value` | Input: what it reads (radians, volts…). Read only. |
| `self.vars.hdg_knob.multiturn_pos` | Resolver or synchro input: the angle counting whole turns, in radians. |
| `self.vars.hdg_knob.velocity` | Resolver or synchro input: how fast it turns, in radians per second. |
| `self.vars.hdg_knob.is_valid` | Input: `False` when the reading cannot be trusted (no excitation, overflow). |

`is_enable` is the old name of `enable`: it still works, with a warning in the logs.

## `self.sim`: your simulators

`self.sim.xplane`, `self.sim.msfs`, `self.sim.prosim`, `self.sim.psx`, or the
name you gave a simulator on [Simulators](simulators).

```python
self.heading = self.sim.xplane.dataref("sim/cockpit2/gauges/indicators/heading_AHARS_deg_mag_pilot", hz=20)
self.alt = self.sim.msfs.dataref("INDICATED ALTITUDE", unit="feet", default=0.0)
self.gear = self.sim.xplane.command("sim/flight_controls/landing_gear_toggle")
```

| | |
|---|---|
| `dataref(path, hz=10, unit=None, default=None, write=False)` | Ask for a value, `hz` times per second. Do it in `__init__`. |
| `.value` | The last value; `None` (or `default`) until the simulator sent one. Set it to send a value now. |
| `.is_valid` | The simulator sent this value. |
| `.age` | Seconds since it last changed. |
| `.on_change(callback)` | Call `callback(value)` each time it changes, instead of reading it in `update`. |
| `self.sim.xplane.ready` | Online, and every value this file reads has come. Check it first in `update`. |
| `self.sim.xplane.waiting` | The values that have not come yet. |
| `self.sim.xplane.is_online` | The simulator is connected. |
| `command(name).once()` | Press a command; `.begin()` / `.end()` to hold it. |
| `command(name).send(value)` | MSFS: an event with its value (`HEADING_BUG_SET`, 270). |
| `self.sim.psx.q("Qs117")` | PSX: a Q variable. |

MSFS names are the SDK's SimVars with their unit (`"PLANE ALTITUDE, feet"`).
Use the [Explorer](simulators#see-what-the-simulator-sends) to find X-Plane's.

## `self.ports`: raw ARINC ports

A port set up as a raw port on the [card](arinc-card#a-raw-port-for-logic-files), by its name.

| | |
|---|---|
| `self.ports.fms_out.send(word)` | Send one 32-bit word. |
| `self.ports.fms_out.send_many([w1, w2])` | Send several. |
| `rx = self.ports.efis_raw.reader()` | A reader of the words received (keep it; `None` until the card has set the port up). |
| `word, timestamp_ms = rx.popleft()` | The next word; `IndexError` when there is none. |
| `ArincLabel.Base.pack_oct(270, ssm, sdi, data)` | Build a word (label in octal as written, parity added). |
| `ArincLabel.Base.unpack_oct(word)` | `(parity, ssm, data, sdi, label)`. |

## `self.datarefs`: simulator files (older way)

`self.datarefs.<simulator file>.<name>.value`: the values named in a simulator
file's `"datarefs"` section ([Simulator files](sim-config-files)). Read
`.value`, or set it to send. New files should use `self.sim`.

## What is refused

To protect the values every logic file shares, these raise an error with the
right way in its message:

- `self.vars.adc.cas = 250.0`: set `self.vars.adc.cas.value`.
- `self.vars.<name> = …` or `del self.vars.<name>`: keep your own values on the logic file (`self.my_value = …`).
- A name a unit or simulator does not have (`self.vars.adc.cass = 1`): the message lists the names there are.
- `self.datarefs.<file>.<name> = …`: set `.value`.
- `self.sim.xplane.something = …`: ask with `dataref(...)`, send with `.value`.
