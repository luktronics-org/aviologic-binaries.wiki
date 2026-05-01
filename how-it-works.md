# How Aviologic Works

Aviologic sits between two worlds that do not naturally speak to each other: **real avionics hardware** and **flight simulators**. This page explains what that means, how the software is structured to bridge that gap, and the principles behind that design.

---

## The Challenge

Avionics hardware comes in several fundamentally different forms. An ARINC 429 interface card carries structured data words on a timed serial bus, each word identified by an octal label code with values packed into specific bit fields. A synchro or resolver device encodes shaft angles as analog electrical signals — a completely different physical medium. Discrete and analog I/O cards expose binary switches, voltage levels, and contact closures. Each interface type has its own protocol, its own timing requirements, and its own way of representing information.

Flight simulators work in an entirely different way. They expose their internal state as a collection of **named variables** — a barometric altitude as a float, a flap position as a percentage, a radio frequency as a plain number — available over UDP, a local API, or a network connection.

Connecting real hardware to a simulator has traditionally meant writing custom real-time code for every combination: one bespoke solution for each hardware type, each simulator, each installation. Aviologic replaces all of that with a single unified platform.

---

## The Big Picture

The diagram below shows the three zones Aviologic operates across, and how its internal components connect them.

```mermaid
flowchart LR
    subgraph HW["Avionics Hardware"]
        direction TB
        A1["ARINC 429\nInterface Card"]
        A2["Synchro / Resolver\nInterface"]
        A3["Discrete & Analog\nI/O Card"]
    end

    subgraph AVI["Aviologic"]
        direction TB
        DL["Device Layer\n(hardware communication)"]        
        NS["Unified Variable Namespace\n(engineering values)"]
        LE["Logic Engine\n(Logic Block scripts)"]
        SA["Simulator Adapters\n(X-Plane · ProSim · PSX · FSUIPC)"]
        DL <--> NS
        NS <--> LE
        LE <--> SA
    end

    subgraph SIM["Flight Simulators"]
        direction TB
        S1["X-Plane 11 / 12"]
        S2["ProSim"]
        S3["PSX"]
        S4["FSX / Prepar3D\n(via FSUIPC)"]
    end

    HW <-->|"local network\n(UDP)"| DL
    SA <-->|"local network\nor local API"| SIM
```

All connected hardware devices communicate with the **Device Layer** over the local network. Regardless of interface type, the Device Layer translates each hardware signal into a named engineering value and publishes it to the **Unified Variable Namespace** — altitude in feet, heading in degrees, a switch state as true or false. The **Logic Engine** runs user-written scripts that read and write those values. The **Simulator Adapters** handle the different protocols each flight simulator requires.

---

## The Components

### Device Layer

Discovers and maintains connections to all hardware boards on the local network. It keeps fast, continuous communication with each device — receiving decoded values from ARINC 429 cards, synchro and resolver interfaces, and discrete and analog I/O boards, and dispatching outgoing commands. The real-time bus timing and signal processing are handled by the hardware itself; the Device Layer exchanges data with those boards as quickly and reliably as the network allows. Protocol-level details stay inside the Device Layer; nothing above it ever works with raw signals or encoded data words directly.

### Interface Configuration

Each hardware interface type brings its own configuration layer. ARINC 429 cards use **Equipment Files** — JSON definitions that describe which labels a specific avionics unit uses and how each value is encoded. Synchro and I/O interfaces have their own configuration schemes for channel assignment, scaling, and direction. In every case, the outcome is the same: named engineering values ready for use in Logic Blocks.

### Logic Engine

The scripting layer. Each **Logic Block** is a small Python file that implements a mapping — read a hardware variable, optionally transform it, and write it to a simulator variable, or the reverse. Multiple Logic Blocks run concurrently and independently. One block faulting or running slowly has no effect on the others or on real-time hardware I/O.

### Simulator Adapters

Manage the connection to each supported flight simulator, translating between the simulator's own protocol and the internal variable format Aviologic uses. From inside a Logic Block, all simulators look identical — just named variables to read and write.

### Unified Variable Namespace

Every piece of data in the system — hardware readings from any interface type, simulator variables from any connected simulator — is accessible through a single consistent interface inside a Logic Block. There is no need to know whether a value came from an ARINC 429 bus, a synchro channel, or a simulator UDP stream; it is always a named variable with an engineering value.

---

## How Data Moves

### Hardware to Simulator

A hardware interface is the source of data — for example, an ARINC 429 card receiving altitude from an Air Data Computer, a synchro channel reading a physical shaft angle, or an I/O card monitoring a switch state. That value must be reflected in the flight simulator.

```mermaid
flowchart TD
    HW1["Hardware interface\n(ARINC 429 · Synchro · I/O)"]
    DEC["Device Layer translates\nraw signal or encoded word\n→ engineering value in correct units"]
    VAR["Value published as\nan Interface Variable\n(e.g. altitude = 35 000 ft, angle = 47.3°)"]
    LB["Logic Block reads the value\noptionally applies conversion\nor range check"]
    DR["Logic Block writes to\na Simulator Dataref\n(e.g. X-Plane barometric altitude)"]
    SIM["Flight simulator\nupdates its internal state"]

    HW1 --> DEC --> VAR --> LB --> DR --> SIM
```

### Simulator to Hardware

The reverse: the simulator is the source of truth and a hardware output must follow — driving a physical indicator, transmitting data back onto a bus, or activating a relay.

```mermaid
flowchart TD
    SIM2["Flight simulator\n(e.g. flap lever position, gear state)"]
    DR2["Simulator Adapter reads\nthe dataref value"]
    LB2["Logic Block reads the value\napplies any required conversion"]
    TX["Logic Block writes to\nan Interface Variable"]
    HW2["Device Layer drives\nthe hardware output\n(synchro indicator · ARINC TX channel · relay / analog out)"]

    SIM2 --> DR2 --> LB2 --> TX --> HW2
```

---

## Design Principles

**One platform, all interface types.** ARINC 429, synchro, resolver, discrete, and analog I/O are all handled by the same application under the same interface. Mixing interface types in a single installation does not require separate tools or separate expertise.

**Isolation.** Every Logic Block runs as an independent task. A script that crashes, throws an error, or takes longer than expected is quarantined automatically — the hardware I/O and all other logic blocks continue running without interruption.

**Hot reload.** Logic Block files can be edited while the application is running and reloaded instantly from the interface. There is no need to restart the application or reconnect devices to test a change.

**Engineering values, not raw signals.** Logic Block authors work with altitude in feet, heading in degrees, or a switch state as a boolean — never with bit offsets, encoded bus words, or raw voltage counts. Each hardware interface type absorbs its own protocol complexity before values reach the scripting layer.

**Multi-simulator.** A single Logic Block can read from one simulator and write to another simultaneously, or switch between simulators at runtime. Changing from X-Plane to ProSim does not require editing the logic.

**Configuration over code.** Adding or changing a hardware configuration means editing a configuration file — not recompiling the application or modifying core code. Most day-to-day customisation never touches Python at all.

---

## Where to Go From Here

| I want to… | Start here |
|---|---|
| Monitor connected devices and check hardware status | [Avionics Interfaces](gui-status-avionics-interfaces) |
| Configure an ARINC 429 device and assign equipment | [ARINC 429 Configurator](gui-configurator-arinc429) |
| Configure a synchro or resolver device | [Synchro Configurator](gui-configurator-synchro) |
| Write or edit a Logic Block script | [Logic Block Programming](logic-programming) |
| Understand the data access API inside a Logic Block | [Reading & Writing Data](logic-data-access) |
| Create or edit an ARINC 429 equipment definition file | [Equipment File Format](arinc-equipment-file-format) |
| Learn the ARINC 429 standard from first principles | [What is ARINC 429?](arinc-intro) |
| Set up a simulator connection | [Simulator Configuration](sim-config-files) |
