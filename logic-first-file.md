# Your first logic file

A **logic file** is a short Python file that runs inside Aviologic, many times a
second. It reads values (from the simulator, from your panels) and sets others
(labels on your instruments, synchro gauges, simulator values).

Your logic files are on **Status › Logic Blocks**.

![Logic Blocks](images/logic-editor.png)

1. **Your logic files**, with their state (RUN, STOP, ERROR) and work time.
2. **New, Reload all, Stop all**.
3. **The open file**: saved or not, and its state.
4. **Save, Save + Reload, Stop, Disable, Debug prints**: see below.
5. **The editor**.
6. **Problems, Output, Data**: what is wrong, what it prints, what it uses.
7. **Open in an external editor**, or in a window of its own.

## Write one

1. Click **New** ② and give it a name, for example `heading`.
2. It opens with a template:

   ```python
   class Logic:
       version = "v1.0.0"
       loop_period_ms = 20

       def __init__(self):
           # Ask the simulator for the values you need, e.g.
           # self.heading = self.sim.xplane.dataref("sim/cockpit2/gauges/indicators/heading_AHARS_deg_mag_pilot")
           pass

       async def update(self):
           # Runs every loop_period_ms: set labels and gauges, e.g.
           # self.vars.<unit>.<label>.value = self.heading.value
           # (self.vars: your boards' variables; self.ports: raw ARINC ports)
           pass
   ```

   - `__init__` runs once: ask for the simulator values you need there.
   - `update` runs every `loop_period_ms` (20 ms: 50 times a second).

3. Fill it in. This one puts X-Plane's heading on the compass of a synchro board:

   ```python
   import math


   class Logic:
       version = "v1.0.0"
       loop_period_ms = 20

       def __init__(self):
           self.heading = self.sim.xplane.dataref(
               "sim/cockpit2/gauges/indicators/heading_AHARS_deg_mag_pilot", default=0.0)

       async def update(self):
           self.vars.compass.value = math.radians(self.heading.value)
   ```

4. Click **Save + Reload** ④. The file starts: its card ① shows **RUN**.

While you type, mistakes are underlined and listed under **Problems**.
Suggestions pop up after `self.vars.`, `self.sim.` and inside `dataref("…")`.

## Where do the names come from?

- `compass`, `irs`, `hdg_m`… are the names you gave on your boards: a [synchro function's name](synchro-board), or a [unit's name on an ARINC port](arinc-card) and its label's name.
- The simulator's names (`sim/cockpit2/…`) come from the simulator: find them with the [Explorer](simulators#see-what-the-simulator-sends).
- Easiest: on [Vars and datarefs](vars-and-datarefs) or in the Explorer, right-click a value and copy its line of code.

## Check what it does

Under the editor ⑥:

- **Problems**: errors in the file, and an error while it runs, on its line.
- **Output**: what the file prints. Turn on **Debug prints** to see your `print(...)`.
- **Data**: what the file uses, live, with the line it is on.

![Data](images/logic-data.png)

1. **Data**: this tab.
2. **What the file uses**: simulator values, variables and ports, live, with the line they are on.

## Start, stop, enable

| | |
|---|---|
| **Save** | Saves without restarting the file. |
| **Save + Reload** | Saves and runs the new version. If it does not compile, it is saved, and the old version keeps running. |
| **Stop / Start** | Stops it, or starts it again. |
| **Disable** | It does not run, even after a restart, until enabled. |
| **Debug prints** | Shows its `print(...)` in Output. |

Right-click a file in the list for the same actions, **Duplicate**, **Delete**
and **Open in External Editor** (saving there reloads it here). **New**,
**Reload all** and **Stop all** are on top.

Next: the [cookbook](logic-cookbook) has a file for most cockpit jobs, and the
[reference](logic-reference) lists everything a logic file can use.
