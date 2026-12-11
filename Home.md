# Aviologic

Aviologic connects your cockpit hardware to your flight simulator. It drives
ARINC 429 instruments and panels and synchro gauges from X-Plane, MSFS, ProSim
or PSX, and lets you write small Python files ("logic files") for everything
in between.

![Aviologic](images/home.png)

## What Aviologic supports

| | |
|---|---|
| **Simulators** | X-Plane 11 and 12<br>Microsoft Flight Simulator 2020 and 2024<br>ProSim, every aircraft (737, A320…)<br>Aerowinx PSX |
| **Interface hardware** | **ARI-10**: ARINC 429, 5 TX and 5 RX ports, 12.5k or 100k; ARINC 708 on a slot with its module (firmware v1.0.0 or newer)<br>**A429-8**: ARINC 429, 4 TX and 4 RX ports (firmware v4.0.0 or newer)<br>**SSD3-10**: synchro, 10 channels in 5 module slots: synchro, resolver, RVDT, tachometer and analog outputs, a 400 Hz reference, and inputs (firmware v3.2.0 or newer)<br>**SSD-10**: synchro, 10 output channels (firmware v2.6.0 or newer) |
| **Computer** | Windows 10 or 11, 64-bit, in the [releases](https://github.com/luktronics-org/aviologic-binaries/releases). Linux and macOS on request. |
| **Logic files** | Python, written in Aviologic's own editor or any other. |

[Boards](boards) has the details of each board, and [Simulators](simulators) of
each simulator: how it connects, and what it needs.

## Your first hour

1. [Install and start Aviologic](install).
2. [Add your boards](boards): they are found on your network by themselves.
3. Wire them: [an ARINC 429 card](arinc-card) to its equipment units, [a synchro board](synchro-board) to its gauges.
4. [Connect your simulator](simulators).
5. [Write your first logic file](logic-first-file), then pick what you need from the [cookbook](logic-cookbook).

## How it fits together

```
 Simulator ──network──► Aviologic ──network──► Boards ──wires──► Instruments
 (X-Plane, MSFS,        logic files              ARINC 429 card    and panels
  ProSim, PSX)          decide what goes where   synchro board
```

- A **board** (ARINC 429 card, synchro board) talks to your instruments. Aviologic finds it on the network.
- An **equipment unit** describes what an ARINC instrument or panel sends or receives: its labels. You wire units to the card's ports.
- A **synchro function** is one gauge output (or input) of a synchro board.
- A **logic file** reads simulator values and sets labels and gauges, or the other way round. Each one is a short Python file that runs on its own.

## All pages

**Using the app:**
[The main window](main-window) ·
[Boards](boards) ·
[ARINC 429 card](arinc-card) ·
[Equipment Editor](equipment-editor) ·
[Synchro board](synchro-board) ·
[Simulators](simulators) ·
[Vars and datarefs](vars-and-datarefs)

**Logic files:**
[Your first logic file](logic-first-file) ·
[Cookbook](logic-cookbook) ·
[Logic file reference](logic-reference)

**Reference:**
[Equipment file format](arinc-equipment-file-format) ·
[ARINC label library](arinc-logic-api) ·
[ARINC 708 (ARI-10)](arinc708-logic-api) ·
[Simulator files](sim-config-files) ·
[What is ARINC 429?](arinc-intro) ·
[Standard labels](arinc-standard-labels) ·
[Using an AI assistant](ai-guide)

**Help:**
[Troubleshooting](troubleshooting) ·
[Networking](troubleshooting-networking)
