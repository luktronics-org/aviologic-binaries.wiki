# Using AI Assistance to Edit Configuration Files

This page explains how to use any AI assistant (ChatGPT, Claude, GitHub Copilot, or similar tools) to create and edit the three main file types in Aviologic: **Logic Block files**, **ARINC 429 Equipment Definition files**, and **Simulator Configuration files**.

The wiki documentation for each file type is a complete, authoritative reference — ideal context for an AI assistant. Pasting the relevant pages into a chat session before asking your question gives the model everything it needs to produce accurate, schema-compliant output.

---

## 1. How It Works

AI language models produce significantly better output when they are given the precise specification for the format they are targeting, rather than relying solely on their training data.

The workflow is simple:

1. Open the relevant wiki page(s) listed in each section below.
2. Copy the full page content and paste it into your AI chat as context — or attach the `.md` file directly if the tool supports file uploads.
3. Describe your task in plain language.
4. Review the output and iterate.

> **Tip:** Paste the context pages *before* asking your question. Most AI tools retain the context for the rest of the conversation, so you only need to do this once per session.

---

## 2. Logic Block Files

Logic Block files are Python scripts that run inside Aviologic to bridge hardware interfaces with flight simulators. The wiki contains four pages that together form a complete specification of the API.

### Context pages to provide

| Wiki page | What it covers | When to include |
|---|---|:---:|
| [Overview & Concepts](logic-programming) | File structure, `Logic` class shape, lifecycle methods | Always |
| [Reading & Writing Data](logic-data-access) | `self.vars`, `self.datarefs`, `self.devices`, `self.sim` | Always |
| [API Quick Reference](logic-reference) | Imports, `print()` behaviour, error handling | Always |
| [Examples & Patterns](logic-examples) | Five complete worked scripts and reusable patterns | Recommended |
| [ARINC 429 Logic API](arinc-logic-api) | `ArincLabelBNR/BCD/DISCRETE` constructors and properties | ARINC work only |

### Example prompts

**Create a new logic file from scratch**

```
Using the Logic Block documentation below, create a new Logic Block file for the
following task:

Read the gear position from ProSim dataref "aircraft.gear_position" (0.0 = up,
1.0 = down) and write it to the interface variable "GEAR_POS_SYNCHRO" as a
float. Poll every 50 ms. Cache the dataref reference in __init__.

<paste logic-programming.md, logic-data-access.md, logic-reference.md>
```

**Extend an existing logic file**

```
Using the Logic Block documentation below, extend the script I am about to paste
by adding edge detection on the "PUSH_TO_TALK" variable so the action only fires
on the rising edge (False → True transition).

[paste your existing script]

<paste logic-programming.md, logic-data-access.md, logic-examples.md>
```

**Port a script from one simulator to another**

```
Using the Logic Block documentation below, convert the ProSim dataref accesses in
the script I will paste so they instead read from X-Plane datarefs. Keep all
variable names and logic identical; only change the simulator-specific access
calls. Map:
  - ProSim "aircraft.altitude_ft"  → X-Plane "sim/flightmodel/position/elevation"
  - ProSim "aircraft.ias_kt"       → X-Plane "sim/flightmodel/position/indicated_airspeed"

[paste your existing script]

<paste logic-data-access.md>
```

**Debug unexpected behaviour**

```
Using the Logic Block documentation below, review the script I will paste and
explain why the output variable updates correctly on the first loop cycle but
reads stale values on subsequent cycles. Suggest a fix.

[paste your script]

<paste logic-programming.md, logic-data-access.md, logic-reference.md>
```

**Write a logic file that sends raw ARINC 429 labels**

```
Using the Logic Block and ARINC 429 API documentation below, write a Logic Block
that:
1. Creates an ArincLabelBNR for label 203 (octal), 17 data bits, signed,
   resolution 0.0274658, representing pressure altitude in feet.
2. Every 100 ms, reads the "ALT_FT" interface variable and sends the packed
   label using send_manual_list_fast on device "ARINC_TX", channel 0.

<paste logic-programming.md, logic-data-access.md, arinc-logic-api.md>
```

---

## 3. ARINC 429 Equipment Definition Files

Equipment definition files are JSON files that describe all ARINC 429 labels a specific avionics unit transmits or receives. The format has strict field constraints — providing the reference page eliminates guesswork entirely.

### Context pages to provide

| Wiki page | What it covers | When to include |
|---|---|:---:|
| [Equipment File Format](arinc-equipment-file-format) | Full JSON schema: all fields, allowed values, sub-schemas, complete examples | Always |
| [ARINC 429 Logic API](arinc-logic-api) | Enum values for `data_type`, `SSM`, `SSMFunc`, and channel direction | When you need precise enum names |
| [What is ARINC 429?](arinc-intro) | Background on label codes, word structure, and encoding types | Optional — for context on the standard |

### Example prompts

**Define all labels for a new device**

```
Using the equipment file format documentation below, create a complete equipment
definition JSON file for a Honeywell ADIRU that transmits the following labels:

  - Label 101 (octal): True heading, BNR, 12 bits, signed, resolution 0.0439,
    range 0–360 degrees, TX at 50 ms.
  - Label 203 (octal): Pressure altitude, BNR, 17 bits, signed, resolution
    0.03125, range −2000 to 65000 ft, TX at 50 ms.
  - Label 270 (octal): IRS discrete word 1, DISCRETE, with bit 11 = "align_mode",
    bit 12 = "nav_mode", bit 13 = "att_mode".

<paste arinc-equipment-file-format.md>
```

**Add a new label to an existing file**

```
Using the equipment file format documentation below, add a BCD label to the JSON
file I will paste:
  Label 150 (octal): VOR frequency, BCD, 5 digits (3 before decimal, 2 after),
  RX direction, no SDI, SSM Normal Operation, timing 100 ms, resolution 0.01.

[paste your equipment JSON]

<paste arinc-equipment-file-format.md>
```

**Diagnose a validation or parsing error**

```
The Aviologic equipment editor reports a parsing error for the label entry below.
Using the equipment file format documentation I will provide, identify the field
that violates the schema and show the corrected JSON.

[paste the problematic JSON label entry]

<paste arinc-equipment-file-format.md>
```

---

## 4. Simulator Configuration Files

Simulator configuration files are JSON files that define how Aviologic connects to a flight simulator and which datarefs are exposed to Logic Blocks. The schema differs for each simulator type.

### Context pages to provide

| Wiki page | What it covers | When to include |
|---|---|:---:|
| [Simulator Config Files](sim-config-files) | Full JSON schema for X-Plane, ProSim, and PSX; connection fields, dataref fields, complete examples | Always |
| [Reading & Writing Data](logic-data-access) | How datarefs are accessed inside a Logic Block via `self.datarefs` | When writing a config to match an existing logic file |

### Example prompts

**Create a config for a new simulator connection**

```
Using the simulator configuration file documentation below, create a ProSim
configuration file that:
  - Connects to ProSim at 127.0.0.1, port 8092.
  - Exposes the following datarefs to logic files:
      • "aircraft.altitude_ft"       — FLOAT,   read every 50 ms
      • "aircraft.ias_kt"            — FLOAT,   read every 50 ms
      • "aircraft.gear_position"     — FLOAT,   read every 100 ms, alias "gear_pos"
      • "switches.landing_light_left"— BOOLEAN, read every 200 ms

<paste sim-config-files.md>
```

**Add a batch of datarefs to an existing config**

```
Using the simulator configuration file documentation below, add the following
X-Plane datarefs to the config I will paste. All should be read-only at 20 Hz
except the last one, which must be write-only:
  - sim/cockpit/radios/nav1_freq_hz
  - sim/cockpit/radios/nav2_freq_hz
  - sim/cockpit/autopilot/altitude       (alias: "ap_alt")
  - sim/cockpit/electrical/beacon_lights_on  ← write-only

[paste your config JSON]

<paste sim-config-files.md>
```

**Configure array datarefs (X-Plane)**

```
Using the simulator configuration file documentation below, show me how to add
the X-Plane gear deploy ratio array "sim/aircraft/parts/acf_gear_deploy" so
that only index 0 (nose gear) and index 1 (left main) are read individually
and accessible by separate aliases in logic files.

<paste sim-config-files.md>
```

---

## 5. Tips for Effective Prompting

| Tip | Why it matters |
|---|---|
| **Paste context before asking** | The model treats the spec as ground truth rather than relying on training data, which eliminates hallucinated field names and values. |
| **Be specific about units, ranges, and data types** | For equipment and config files these values map directly to JSON fields; vague descriptions produce vague output. |
| **Ask for inline comments in generated code/JSON** | Makes it easy to verify the output against the spec and simplifies future edits. |
| **Iterate in small steps** | Ask for one label or one dataref at a time, verify it, then expand. Correcting a small block is faster than fixing a large file with multiple errors. |
| **Quote schema field names exactly** | Use the exact field names from the wiki (e.g. `bcd_digits`, `value_resolution`, `read_frequency_hz`) in your prompt — the AI will match them precisely in the output. |
| **Include your existing file** | When extending an existing file, always paste its current state. The AI preserves the parts you did not ask to change. |

---

## Related Pages

- [Logic Block Overview & Concepts](logic-programming)
- [Reading & Writing Data](logic-data-access)
- [API Quick Reference](logic-reference)
- [Examples & Patterns](logic-examples)
- [ARINC 429 Logic API](arinc-logic-api)
- [Equipment File Format](arinc-equipment-file-format)
- [Simulator Configuration Files](sim-config-files)
