# Simulators

Aviologic works with four simulators. Each one connects in its own way, so
read its part below before you set it up.

| Simulator | Connects by | Can run on another PC | Aviologic must run on | Values are named |
|---|---|---|---|---|
| **X-Plane 11 and 12** | UDP | Yes | Windows, Linux, macOS | datarefs: `sim/cockpit2/…` |
| **MSFS 2020 and 2024** | SimConnect's network port | Yes | Windows, Linux, macOS | SimVars: `"PLANE ALTITUDE, feet"` |
| **ProSim** | ProSim's SDK | Yes | **Windows** | ProSim's datarefs |
| **Aerowinx PSX** | PSX's network port | Yes | Windows, Linux, macOS | Q variables: `Qs…`, `Qh…`, `Qi…` |

## The simulators

### X-Plane 11 and 12

X-Plane sends its values to Aviologic over UDP, the way X-Plane's own network
features work. Logic files read and write datarefs, send commands, and know
when X-Plane is paused.

- X-Plane must accept network traffic: in X-Plane 12, **Settings › Network** must not be set to **Disable Incoming Traffic**.
- Aviologic finds X-Plane on the network by itself.
- When Aviologic knows X-Plane's folder, it also knows the datarefs of the aircraft you fly (its plugins' own, a Zibo's `laminar/B738/…`).

**X-Plane 12 on the same PC: the web API.** From version 12.1.1, X-Plane also
has a web API. X-Plane accepts it only from the PC it runs on: its connections
are not authenticated yet, so X-Plane keeps them local. When Aviologic runs on
the same PC as X-Plane 12, the web API adds:

- the full list of datarefs with their types;
- writes in the dataref's own type: whole arrays and texts, not only numbers;
- a warning when a logic file writes a read-only dataref;
- up to 20000 values watched in the Explorer (3000 over UDP).

With X-Plane on another PC, everything else works the same over UDP.

### Microsoft Flight Simulator 2020 and 2024

MSFS talks to Aviologic over SimConnect's network port. Aviologic does not
need Microsoft's SimConnect DLL, so it can run on another PC, and on another
operating system, than MSFS. MSFS sends a value only when it changes.

- Values are SimVars, named with their unit as in Microsoft's SDK: `"PLANE ALTITUDE, feet"`.
- Logic files send events: `self.sim.msfs.command("AP_MASTER").once()`, or with a value: `.send(270)`.

MSFS must accept network connections. On the MSFS PC, edit `SimConnect.xml`
(in the same folder as MSFS's `UserCfg.opt`) and add, inside
`<SimBase.Document>`:

```xml
<SimConnect.Comm>
    <Descr>Aviologic</Descr>
    <Protocol>IPv4</Protocol>
    <Scope>global</Scope>
    <Address>0.0.0.0</Address>
    <Port>500</Port>
    <MaxClients>64</MaxClients>
    <MaxRecvSize>41088</MaxRecvSize>
</SimConnect.Comm>
```

Then restart MSFS.

### ProSim

Aviologic talks to ProSim through ProSim's own SDK, which is the same for
every ProSim aircraft (737, A320…). ProSim sends a value when it changes, and
gives its list of datarefs with their types when Aviologic connects.

- **Aviologic must run on Windows**: ProSim provides its SDK for Windows only.
- ProSim itself can run on another PC.

### Aerowinx PSX

Aviologic connects to PSX's main server as a PSX client. Values are PSX's Q
variables (`Qs…`, `Qh…`, `Qi…`).

## Your simulators in Aviologic

Your simulators are on **Status › Simulator Interface**.

![A simulator](images/simulator-connection.png)

1. **Your simulators**, with their state and address.
2. **Add**: a simulator.
3. **Its state**: ONLINE when it answers.
4. **Its tabs**: Connection, Datarefs, Explorer, File, Messages.
5. **Connection**: where it is.
6. **Save + Connect**.
7. **Disable, Reload, Delete**.

### Add a simulator

1. Click **Add** ② and pick the simulator.
2. On **Connection** ⑤, set where it is (see below).
3. Click **Save + Connect** ⑥. It turns **ONLINE** ③ when the simulator answers.

You can also skip this: when a logic file uses `self.sim.xplane` (or `msfs`,
`prosim`, `psx`) and there is none yet, it is added for you, on this PC.

On **Connection**:

| Simulator | Host | Port | Also |
|---|---|---|---|
| **X-Plane** | Empty: found on the network by itself. Or its PC's address. | 49000 | **X-Plane folder**: usually found by itself. **Use the web API**: on, for X-Plane 12 on this PC. |
| **MSFS** | `127.0.0.1` on this PC, or the MSFS PC's address. | 500, as in `SimConnect.xml` | |
| **ProSim** | The address of the PC running the ProSim server. | | |
| **PSX** | The address of the PC running PSX's main server. | 10747 | |

## See what the simulator sends

**Datarefs**: every value your logic files ask for, live.

![Datarefs](images/simulator-datarefs.png)

1. **Filter**: by name or logic file.
2. **The values**: value, rate, read or written (R/W), how often it changed, and which logic files use it.

**Explorer**: find the dataref you need. Flip a switch in the cockpit, see which value moves:

![Explorer](images/simulator-explorer.png)

1. **Watch**: type a prefix (`sim/cockpit2/switches/`) or a word (`beacon`), and click **Watch**.
2. **Baseline**: click it once the values have come.
3. **Only what changed since the baseline**: on after Baseline. Now flip the switch in the simulator.
4. **The list**: only what changed, here the landing lights.
5. **Explorer: … watched**: shown on top while the Explorer watches; **Stop** ends it.

Right-click a value to **copy the line of code** for your logic file, or
double-click its value to write a new one to the simulator.

## Good to know

- **Disable** keeps a simulator in your list without connecting; **Delete** removes it.
- **⏸ PAUSED** on its card: the simulator is paused.
- **Messages** shows what went wrong when it does not connect.
- Two simulator files with the same host share one connection.
