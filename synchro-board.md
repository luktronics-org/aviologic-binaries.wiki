# Synchro board

Each gauge on a synchro board is a **function**: which channels it uses, what
kind of signal (synchro, resolver, analog…) and its voltage. Your logic files
then set its value.

Select the board on **Status › Avionics Interfaces** and click **Edit**.

![Editing a synchro board](images/synchro-sheet.png)

1. **The board**: its channels and what each one drives.
2. **Functions**: name, mode, channels, voltage, rate.
3. **Add a function**.
4. **TEST**: try a function: see below.
5. **Edit…, Remove**: the selected function.
6. **Done**: closes the set-up.

**Every change is applied to the board at once**: there is nothing to save.

## Add a function

1. Click **Add a function** ③, or a free channel on the drawing ①.
2. Give it a **name**: what your logic files will write (`compass`).
3. Pick its **mode** and its **channels**. Only the modes your board's modules take are offered.
4. Set its voltage, offset and max rate (how fast the needle may move).
5. OK. Select a function and click **Edit…** to change it, **Remove** to delete it ⑤.

| Mode | For | Value your logic file writes |
|---|---|---|
| Synchro 3 phase, synchro 2 phase, resolver | Compasses, HSIs, ADIs, drums | An angle in **radians** (`math.radians(270)`); several turns allowed |
| RVDT | Position indicators | −1 to +1 |
| Tachometer | RPM gauges | 0 to 60 |
| Analog | Fuel, temperature, DC gauges | Volts, within the range you set |
| 400 Hz reference | The excitation your synchros need | Nothing: it just runs |
| Resolver input, synchro input, analog input, RVDT input | Knobs and sensors (input modules) | Read only: the logic file reads it |

## Test an output

Click **TEST** on a function's row. Its test card opens on the drawing.

![Testing an output](images/synchro-test-card.png)

1. **OUTPUT**: turn it on.
2. **The dial**: turn its knob: the gauge follows.
3. **ZERO**: back to 0.
4. **USE AS OFFSET**: needle not on zero when it should be? Bring it there with the knob, then click this: that position becomes the zero.
5. **RATE**: how fast it moves.

After any change, all the outputs are off until you turn them on from a test
card. **Done** puts them back as configured.

## Good to know

- **EXT SYNC**, the switch on the drawing at the REF terminal: on, the board follows an external 400 Hz reference.
- **FIND ME** on the drawing blinks the board's LED.
- The SSD3-10 shows each slot's module. A channel whose module does not take a mode is greyed out for it.
- Firmware v3.2.0 or newer is needed on the SSD3-10.
