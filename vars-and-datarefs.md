# Vars and datarefs

**Status › Vars and Datarefs** shows every value Aviologic handles, live: the
labels and gauges of your boards on top, the simulator values your logic files
use below.

![Vars and Datarefs](images/vars-datarefs.png)

1. **Find** a unit, a label or a word; or pick one board.
2. **Your boards' variables**, by board and unit: each label with its type, number, SSM, SDI and period, and its state (**ok**, **timeout** or **off**).
3. **Filter** the simulator values, or pick one logic file.
4. **Simulator values**: by simulator, with their rate, read or written (R/W), and which logic files use them.

## Copy a line of code

Right-click a variable: the first entry copies its line of code, for example
`self.vars.irs.hdg_m.value`, to paste into your logic file. **Show the value
as** shows it in hex, binary or octal instead.

## See a label's word

Double-click a label, or right-click › **Word view…**: its 32-bit word, bit by bit, live.

## Hold a value for a test

Right-click a label or a synchro output and choose **Hold for test…**. A window
opens where you set its value (and SSM) by hand:

![Hold](images/hold-dialog.png)

1. **Value**, **Set**, **SSM**: what the instrument gets now. The word above shows it bit by bit.
2. **Release**: back to the logic files.

While it is held, what the logic files write to it waits aside. A bar on top
of the page lists what is held.

Use it to check an instrument against a known value, or to find out which
needle a synchro channel drives.
