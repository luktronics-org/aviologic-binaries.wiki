# Logic file cookbook

Short files for common cockpit jobs. Each one works as it is (they are tested
with every release): copy it into a new logic file, then change the names to
yours. New to logic files? Start with [Your first logic file](logic-first-file).

The names used here come from an example cockpit: an ARINC card with an IRS
(`irs`), an ADC (`adc`), an MCP panel (`mcp`) and raw ports `fms_out` and
`efis_raw`; a synchro board with a compass (`compass`), an altimeter drum
(`alt_drum`) and a heading knob (`hdg_knob`).

| Job | Example |
|---|---|
| A simulator value on an ARINC instrument | [X-Plane heading → IRS label](#x-plane-heading-on-an-arinc-label) |
| A simulator value on a synchro gauge | [MSFS altitude → altimeter drum](#msfs-altitude-on-a-synchro-gauge) |
| A panel's selection to the simulator | [MCP heading → X-Plane autopilot](#a-panels-selection-to-the-simulator) |
| A knob to simulator commands | [Resolver knob → heading bug](#a-knob-to-simulator-commands) |
| Instruments flag when the simulator stops | [Flags while paused](#flags-while-the-simulator-is-paused) |
| Words you build yourself | [Raw port: send](#raw-port-send-words-you-build) · [Raw port: read](#raw-port-read-every-word) |
| Existing simulator files | [The older way](#the-older-way-simulator-file-datarefs) |

## X-Plane heading on an ARINC label

The IRS's magnetic heading label follows X-Plane. When X-Plane is not running,
the label's SSM says *Failure Warning*, so the instrument shows its flag.

```python
class Logic:
    """X-Plane's magnetic heading on the IRS's heading label (hdg_m)."""

    def __init__(self):
        self.heading = self.sim.xplane.dataref(
            "sim/cockpit2/gauges/indicators/heading_AHARS_deg_mag_pilot", hz=20)

    async def update(self):
        hdg_m = self.vars.irs.hdg_m
        if not self.sim.xplane.ready:  # X-Plane not running, or no value yet
            hdg_m.ssm = 0              # Failure Warning: the instrument shows its flag
            return
        heading = self.heading.value   # 0 to 360
        if heading > 180:
            heading -= 360             # the label holds -180 to +180
        hdg_m.ssm = 3                  # Normal Operation
        hdg_m.value = heading
```

- `self.sim.xplane.ready`: X-Plane is online and sent every value this file asked for.
- ARINC heading labels hold −180° to +180°, X-Plane gives 0° to 360°: convert.
- SSM for BNR labels: `3` Normal Operation, `0` Failure Warning, `1` No Computed Data, `2` Functional Test.

## MSFS altitude on a synchro gauge

An altimeter drum turned by a synchro, one turn per 1000 ft.

```python
import math


class Logic:
    """MSFS's altitude on an altimeter drum driven by a synchro: one turn per 1000 ft."""

    def __init__(self):
        self.altitude = self.sim.msfs.dataref("INDICATED ALTITUDE", unit="feet", default=0.0)

    async def update(self):
        turns = self.altitude.value / 1000.0
        self.vars.alt_drum.value = turns * 2 * math.pi  # synchro angles are in radians
```

- MSFS values are named as in its SDK, with their unit: `"INDICATED ALTITUDE"`, `unit="feet"`.
- `default=0.0`: the value until MSFS sends one (otherwise `None`).
- Synchro angles are in **radians**: one turn is `2 * math.pi`.

## A panel's selection to the simulator

The heading selected on your MCP panel (received on an RX port) is sent to
X-Plane's autopilot.

```python
class Logic:
    """The heading selected on the MCP panel (ARINC, received) sent to X-Plane's autopilot."""

    def __init__(self):
        self.ap_heading = self.sim.xplane.dataref("sim/cockpit/autopilot/heading_mag", write=True)
        self.sent = None

    async def update(self):
        mcp_hdg = self.vars.mcp.mcp_hdg
        if mcp_hdg.is_timeout:          # the panel stopped sending
            return
        heading = mcp_hdg.value % 360
        if heading != self.sent:        # send changes only
            self.ap_heading.value = heading
            self.sent = heading
```

- Set `.value` on a dataref to send it: here only when it changes.
- `.is_timeout`: the panel stopped sending this label.

## A knob to simulator commands

A heading knob read by a resolver input clicks X-Plane's heading bug, one click
per 10° turned.

```python
import math

STEP = math.radians(10)  # one click of X-Plane's heading bug per 10° turned


class Logic:
    """A heading knob read by a resolver input steps X-Plane's heading bug."""

    def __init__(self):
        self.up = self.sim.xplane.command("sim/autopilot/heading_up")
        self.down = self.sim.xplane.command("sim/autopilot/heading_down")
        self.last = None

    async def update(self):
        knob = self.vars.hdg_knob
        if not knob.is_valid:           # no excitation on the resolver
            return
        position = knob.multiturn_pos   # radians, counting whole turns too
        if self.last is None:
            self.last = position
        while position - self.last >= STEP:
            self.up.once()
            self.last += STEP
        while self.last - position >= STEP:
            self.down.once()
            self.last -= STEP
```

- `multiturn_pos` counts whole turns too: turn as far as you like.
- `command(name).once()` presses a simulator command; MSFS events take a value with `.send(value)`.

## Flags while the simulator is paused

The IRS stops sending and the compass turns off while X-Plane is paused or off:
the instruments show their flags.

```python
class Logic:
    """The IRS and the compass go quiet (their flags show) while X-Plane is paused or off."""

    def __init__(self):
        self.paused = self.sim.xplane.dataref("sim/time/paused", default=0)

    async def update(self):
        running = self.sim.xplane.is_online and not self.paused.value
        self.vars.irs.enable = running      # every label of the unit stops or sends
        self.vars.compass.enable = running  # the synchro output turns off or on
```

- `enable` on a unit switches all its labels; on a synchro output, the output.

## Raw port: send words you build

For equipment you don't describe in a file: build the 32-bit words yourself
and send them on a raw TX port (here `fms_out`, set up on the [card](arinc-card#a-raw-port-for-logic-files)).

```python
from resources.libs.arinc_lib.arinc_lib import ArincLabel


class Logic:
    """A word built by hand, sent once a second on the raw TX port fms_out."""

    loop_period_ms = 1000

    async def update(self):
        word = ArincLabel.Base.pack_oct(270, ssm=0, sdi=0, data=0b101)  # label 270, bits set
        self.ports.fms_out.send(word)
```

- `pack_oct(label, ssm, sdi, data)`: the label in octal as written (`270`), `data` the 19 data bits. Parity is added.
- `send_many([...])` sends several words at once.

## Raw port: read every word

Every word received on a raw RX port (here `efis_raw`), printed. Turn on
**Debug prints** to see them in Output.

```python
from resources.libs.arinc_lib.arinc_lib import ArincLabel


class Logic:
    """Every word received on the raw RX port efis_raw, printed (turn Debug on to see it)."""

    def __init__(self):
        self.rx = None

    async def update(self):
        if self.rx is None:
            self.rx = self.ports.efis_raw.reader()  # None until the card has set the port up
            if self.rx is None:
                return
        while True:
            try:
                word, timestamp_ms = self.rx.popleft()
            except IndexError:  # nothing more for now
                break
            _parity, ssm, data, sdi, label = ArincLabel.Base.unpack_oct(word)
            print(f"label {label} sdi {sdi} ssm {ssm} data {data:#x}")
```

- Keep the reader: each one has its own position in the received words.
- `unpack_oct(word)` gives parity, SSM, data, SDI and the label (as `0o203`).

## The older way: simulator file datarefs

Logic files written before `self.sim` read values named in a simulator file's
`"datarefs"` section (see [Simulator files](sim-config-files)). That still works:

```python
class Logic:
    """The older way, still supported: values named in a simulator file's "datarefs"."""

    async def update(self):
        # sim/xplane.json: "datarefs": {"ias": {"path": "sim/flightmodel/position/indicated_airspeed", ...}}
        self.vars.adc.cas.value = self.datarefs.xplane.ias.value
```

For new files, ask the simulator directly with `self.sim.<simulator>.dataref(...)`.

## Common mistakes

| You wrote | What happens | Write instead |
|---|---|---|
| `self.vars.adc.cas = 250.0` | Refused: *adc.cas is a label: set its value (adc.cas.value = 250.0)* | `self.vars.adc.cas.value = 250.0` |
| `self.heading = 271.0` where `self.heading` is a dataref | Your handle is lost; nothing is sent | `self.heading.value = 271.0` |
| `def update(self):` | The file stops with an error | `async def update(self):` |
| `self.vars.compas.value` (a typo) | Error: *No variable "compas" on any board (there are: …)* | the exact name, from [Vars and datarefs](vars-and-datarefs) |
| `self.vars.compass.value = 270` (degrees) | The gauge goes round many times | `math.radians(270)` |
| `self.vars.my_counter = 0` | Refused: *self.vars takes no new names* | `self.my_counter = 0` (in `__init__`) |
