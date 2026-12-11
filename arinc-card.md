# ARINC 429 card

You tell the card what is on each of its ports: which **equipment units** (an
IRS, an ADC, an MCP panel…) or a **raw port** for your logic files.

Select the card on **Status › Avionics Interfaces** and click **Edit**.

![Editing a card](images/arinc-sheet.png)

1. **The card**: its ports and what each one is wired to. Arrows show which way the data goes: **TX** ports send to your instruments, **RX** ports receive from your panels.
2. **The ports**: what each one is used for, its speed and its units or name. Click one to set it up.
3. **TEST**: try a port: see below.
4. **Card details**: its name, description, and **Card on**.
5. **Reset configuration…**: clears every port.
6. **Done**: closes the set-up.

## Wire units to a port

Click a port, on the drawing or in the list. Its card opens:

![A port's card](images/arinc-port-card.png)

1. **Used for**: *Equipment units*, or *Raw port*.
2. **Speed**: the bus speed of your instrument, 12.5k or 100k. Or tick **Take the speed from the equipment**.
3. **Equipment**: your equipment files. Drag one or more onto the port.
4. **Units on this port**: each becomes a variable your logic files use, named after the file (`mcp` here). Double-click the name to change it.
5. **Remove unit**: takes the selected unit off the port.
6. **Clear port**: frees the port.
7. **APPLY**: puts the port on the card, at once.

No equipment file for your instrument yet? Make one in the [Equipment Editor](equipment-editor).

## A raw port for logic files

For words you build or read yourself in a logic file:

1. Click a free port, **Used for**: *Raw port*.
2. Give it a name, for example `fms_out`.
3. **APPLY**.

Your logic files use it as `self.ports.fms_out`: see the [cookbook](logic-cookbook#raw-port-send-words-you-build).

## Test a port

Click **TEST** on a port's row. Its test card opens over the drawing.

**TX port**: every label of its units, with its value and its switch.

![Testing a TX port](images/arinc-test-tx.png)

1. **TEST**: lit while the port's card is open.
2. **PORT**: the whole port on or off.
3. **Value**: double-click, type, Enter: it is sent.
4. **On**: switch one label off to see your instrument's flag.

While the test card is open, the logic files' writes to these labels wait; they
come back when you close it.

**RX port**: the labels your panel sends, live, with their period, and
**TIMEOUT** when one stops. A raw RX port shows the words as they come.

![Testing an RX port](images/arinc-test-rx.png)

## Change or clear a port

- Units added to a port already on the card go on live.
- **Remove unit**, or **Clear port**: Aviologic asks first (naming the logic files that use it), then loads the card again. Its other ports are kept.

## Good to know

- A port's LED on the drawing lights in the colour of its speed: green 12.5k, orange 100k.
- If two units on one port state different speeds, the port keeps its own speed and warns you.
- The configuration is not saved while it has problems: they are listed under the ports.
