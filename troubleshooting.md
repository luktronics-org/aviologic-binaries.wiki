# Troubleshooting

## A board is not found

- Is it powered, and on the same network as the PC (an Ethernet cable to the same router or switch)?
- Did you allow Aviologic on **private networks** when Windows asked? If not: Windows Settings › Firewall › Allow an app through firewall › tick Aviologic for *Private*.
- More on [Networking](troubleshooting-networking).

## A board shows WARNING or goes OFFLINE

Select it: the message under its name says why. **Reload** connects it again.
The cable unplugged or Wi-Fi off is reported once in the Logs, and Aviologic
reconnects by itself when the network is back.

## The simulator stays OFFLINE

- Is the simulator running, with a flight loaded?
- **Host**: `127.0.0.1` on this PC, otherwise its PC's address. Check it on the simulator's **Connection** tab.
- MSFS: `SimConnect.xml` must have the network entry: see [Simulators › MSFS](simulators#microsoft-flight-simulator-2020-and-2024).
- The simulator's **Messages** tab says what went wrong.

## My instrument shows a flag or nothing

1. On [Vars and datarefs](vars-and-datarefs), find its label: is its value right, its state **ok**, its SSM 3 (*Normal Operation*)?
2. On the card, **TEST** its port: does the instrument react when you set the value by hand?
3. Check the port's **speed**: 12.5k or 100k, as the instrument expects.

## A gauge does not move, or moves wrong

- **TEST** its function on the [synchro board](synchro-board#test-an-output) and turn **OUTPUT ON**.
- Angles are in **radians** in logic files: `math.radians(270)`, not `270`.
- Off by a fixed angle: set its offset with **USE AS OFFSET**.

## A logic file shows ERROR

Open it on **Logic Blocks**: the error is under **Problems**, marked on its
line. Fix it and **Save + Reload**. Common causes and their messages are in the
[cookbook](logic-cookbook#common-mistakes).

| Message | Means |
|---|---|
| *adc.cas is a label: set its value* | You wrote `= value` on the label: write `.value = value`. |
| *No variable "x" on any board (there are: …)* | A typo, or the board is not configured: the message lists the names. |
| *self.vars takes no new names* | Keep your own values on `self`, not on `self.vars`. |
| *No ARINC raw port named "x"* | Set the port up as a raw port on the card, with that name. |
| *'NoneType' object can't be awaited* | `update` must be `async def update(self):`. |

## The logic file runs but nothing happens

- On its **Data** tab: do the simulator values come (a value, not —)?
- `self.sim.xplane.ready` is `False` until every value the file reads has come: check `self.sim.xplane.waiting` with a `print` and **Debug prints** on.
- Is the right simulator online? The file's simulator is on its Data tab.

## Asking for help

Click the **Version** (top right), then **Copy build info**, and paste it into
your message. On **Logs**, click **Export logs…** and send the zip file with
it, with a description of what you did.
