# Simulator files

Each simulator you add on [Simulators](simulators) is a JSON file in the
`sim` folder of your configuration folder (`config\sim`). The
**Connection** tab writes it for you; this page is for when you want to look
inside, or keep values in the file's `"datarefs"` section (the older way for
logic files, still supported).

```json
{
    "sim_type": "xplane11",
    "name": "xplane",
    "host": "192.168.1.50",
    "port": 49000
}
```

## Fields of every file

| Field | | |
|---|---|---|
| `sim_type` | required | `"xplane11"` (X-Plane 11 and 12), `"msfs"` (2020 and 2024), `"prosim"`, `"psx"` |
| `name` | optional | The name logic files use (`self.sim.<name>`, `self.datarefs.<name>`). Unique. Default: from the file. |
| `host` | | The simulator's PC: `"127.0.0.1"` for this PC. |
| `port` | | See each simulator. |
| `parse` | optional | `false`: the file is skipped, without deleting it. |
| `datarefs` | optional | Values named for logic files: see below. |

Two files with the same `host` and `port` share one connection.

## X-Plane (`"xplane11"`)

| Field | Default | |
|---|---|---|
| `host` | empty | Empty: found on the network by its beacon. Set it when there are several X-Plane PCs. |
| `port` | `49000` | X-Plane's UDP port. |
| `xplane_folder` | found | X-Plane's folder, to list the loaded aircraft's own datarefs. |
| `web_api` | `true` | X-Plane 12 on this PC: use its web API (full dataref list, typed values). |

## MSFS (`"msfs"`)

| Field | Default | |
|---|---|---|
| `host` | `127.0.0.1` | The MSFS PC. |
| `port` | `500` | The port of the IPv4 entry in MSFS's `SimConnect.xml`: see [Simulators › MSFS](simulators#microsoft-flight-simulator-2020-and-2024). |

## ProSim (`"prosim"`)

| Field | Default | |
|---|---|---|
| `host` | `127.0.0.1` | The PC running the ProSim server. |

ProSim needs Windows.

## PSX (`"psx"`)

| Field | Default | |
|---|---|---|
| `host` | `127.0.0.1` | The PSX server's PC. |
| `port` | `10747` | PSX's network port. |

Logic files read Q variables with `self.sim.psx.q("Qs117")` (or
`self.datarefs.psx.Qs117`), without listing them in the file.

## The `"datarefs"` section

Values named here are `self.datarefs.<name>.<alias>.value` in logic files
([example](logic-cookbook#the-older-way-simulator-file-datarefs)). New logic
files can ask the simulator directly with `self.sim.<name>.dataref(path)`
instead, with nothing to write here.

X-Plane:

```json
"datarefs": {
    "ias":   {"path": "sim/flightmodel/position/indicated_airspeed", "mode": "r", "read_frequency_hz": 20},
    "com1":  {"path": "sim/cockpit2/radios/actuators/com1_frequency_hz_833", "mode": "rw"},
    "n2_1":  {"path": "sim/flightmodel/engine/ENGN_N2_[0]", "mode": "r", "read_frequency_hz": 10}
}
```

| Field | Default | |
|---|---|---|
| `path` | required | X-Plane's name; `[0]` for an item of an array. |
| `mode` | required | `"r"`, `"w"` or `"rw"`. |
| `read_frequency_hz` | `1` | How often X-Plane sends it. |
| `write_mode` | `"on_change"` | `"force"`: sent on every write, changed or not. |

ProSim:

```json
"datarefs": {
    "eng1_thrust": {"name": "aircraft.engines.1.thrust", "read_interval_ms": 100}
}
```

| Field | Default | |
|---|---|---|
| `name` | required | ProSim's name for it. |
| `read_interval_ms` | `100` | How often it is read. |
| `type_override` | from ProSim | `"INT32"`, `"BOOLEAN"`, `"BYTE"`, `"FLOAT"`, `"DOUBLE"` or `"STRING"`. |
| `length` | `64` | For `"STRING"`: the longest text. |

After editing a file by hand, select the simulator and click **Reload**.
