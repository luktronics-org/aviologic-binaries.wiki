# Equipment Editor

An **equipment file** describes one ARINC unit, an ADC or an MCP panel for
example: the labels it sends or receives, how each one carries its value, how
often it comes. You wire these files to the card's ports ([ARINC 429
card](arinc-card)), and your logic files then set or read their labels.

Open it from **Tools › Equipment Editor › Open**, or right-click a unit on a
card's port.

![Equipment Editor](images/equipment-editor.png)

1. **Equipment files**: click one to open it. **New equipment file** at the end.
2. **Problems** of the open file: click one to go to it.
3. **The unit**: name, brand, speed.
4. **Labels**: the unit's labels. **Add a label** at the end.
5. **The selected label**, drawn on its 32-bit word: click a field to set it.
6. **Undo, Redo, Revert, Save**.
7. **Live**: try the unit on a card: see below.

Many units come ready-made: download `equipment-examples.zip` from the
[Releases page](https://github.com/luktronics-org/aviologic-binaries/releases)
and copy the files you need into your equipment folder
(`config\arinc\equipment`). Use them as they are, or as a start for your own.

## Make a unit

1. Click **New equipment file** at the end of the file list ① and give it a name.
2. Fill in its **Name**, **Brand** and **Speed** ③ (the bus speed of the real unit, if you know it).
3. Click **Add a label** at the end of the labels table ④.
4. For the label, set:
   - **Label**: its number, in octal, as in the unit's documentation (`206`);
   - **Name**: what your logic files will write (`cas`);
   - **Type**: BNR (a number), BCD (decimal digits) or DISCRETE (bits);
   - **Period**: how often it is sent.
5. On the word ⑤, set its fields: SSM, the value's bits and resolution, SDI. Hover any field for help.
6. **Save** ⑥ (Ctrl+S). Problems are listed ②; a file with errors can still be saved, after a warning.

The value range shown under the word tells you the largest and smallest value the label can carry.

## Pad bits

Some labels carry flags beside their value. Press on a spare bit of the word
and sweep across: those bits get a name, and your logic files set them by that name.

## Live: try a unit on the bus

Click **Live** ⑦ (an ARINC card must be connected) and choose:

- **RX: sniff a panel**: listens on a free RX port and lists the labels your panel sends. Add the ones you see to the file with a click.
- **TX: test the labels on a free port**: sends the file's labels on a free TX port. Flip bits or type values to see what your instrument shows.

![Live TX](images/equipment-editor-live-tx.png)

1. **Live · TX**: the mode you are in.
2. **Port and speed**: a free port of the card, and its speed.
3. **Start / Stop** sending.
4. **The labels under test**: each on its word. Flip a bit, pick an SSM, type a value: it goes out at once.

Right-click a label under test to copy its value, or its word in hex or binary.

## Good to know

- Equipment files have no direction: the port decides. One file serves both a TX and an RX port.
- Two labels with the same number and SDI cannot be told apart by the card: the editor warns you.
- The full file format is on [Equipment file format](arinc-equipment-file-format).
