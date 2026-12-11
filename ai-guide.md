# Using an AI assistant

An AI assistant (ChatGPT, Claude, Copilot…) writes good logic files and
equipment files when you give it the right pages first. This wiki is written to
be pasted into one.

## How

1. Open the pages listed below, copy their text (or attach the `.md` files).
2. Paste them into the chat **before** your question.
3. Describe what you want, with **your own names**: copy them from [Vars and datarefs](vars-and-datarefs) and the [Explorer](simulators#see-what-the-simulator-sends).
4. Paste the answer into a new logic file and **Save + Reload**. Errors show under **Problems**: paste them back into the chat.

## Logic files

Paste [Logic file reference](logic-reference) and [Cookbook](logic-cookbook).
For raw ARINC words, add [ARINC label library](arinc-logic-api).

```
Using the Aviologic pages above, write a logic file that:
- reads X-Plane's indicated airspeed, sim/cockpit2/gauges/indicators/airspeed_kts_pilot;
- sets it on self.vars.adc.cas.value, with SSM 3, or SSM 0 while X-Plane is not ready;
- runs every 50 ms.
My ADC unit is called adc, its airspeed label cas.
```

```
Here is my logic file and the error Aviologic shows. Fix it, keeping the
Aviologic API from the pages above.

<your file>
<the error from Problems>
```

## Equipment files

Paste [Equipment file format](arinc-equipment-file-format). For the meaning of
labels, [What is ARINC 429?](arinc-intro) and [Standard labels](arinc-standard-labels) help.

```
Using the equipment file format above, write the equipment file of a VOR
control panel that sends:
- label 034, VOR frequency, BCD, 4 digits, resolution 0.01 MHz, every 200 ms;
- label 024, selected course, BCD, 3 digits, resolution 1 degree, every 200 ms.
Name it l_vorcp, brand Collins, speed 12.5 kHz.
```

Save the answer as a `.json` file in `config\arinc\equipment`, then open it in
the [Equipment Editor](equipment-editor): it lists any problem.

## Simulator files

Paste [Simulator files](sim-config-files). Usually you don't need it: the
**Connection** tab on [Simulators](simulators) writes these files.

## Good to know

- Tell the assistant the simulator (X-Plane, MSFS, ProSim, PSX) and paste the exact names: it cannot see your setup.
- It may invent dataref names: check them in the Explorer.
- Angles on synchro outputs are in radians, ARINC heading labels are −180° to +180°: assistants often get these wrong. The cookbook shows both.
