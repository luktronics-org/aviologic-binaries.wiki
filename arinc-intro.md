# ARINC 429 — Introduction

> **Notice:** This document has been compiled from multiple reference sources and general knowledge of the ARINC 429 standard. It is provided for informational and educational purposes only and is not a substitute for the official ARINC 429 specification documents. The author makes no warranty as to the accuracy, completeness, or fitness of this information for any particular purpose. Users are solely responsible for verifying that any information used in a design, implementation, or certification context conforms to the applicable official standards. The author shall not be held liable for any errors, omissions, or consequences arising from the use of this material.

## Table of Contents

1. [What Is ARINC 429?](#1-what-is-arinc-429)
2. [The Physical Layer](#2-the-physical-layer)
   - 2.1 [Bus Topology](#21-bus-topology)
   - 2.2 [Modulation and Voltage Levels](#22-modulation-and-voltage-levels)
   - 2.3 [Bit Rates](#23-bit-rates)
   - 2.4 [Clocking and Word Synchronization](#24-clocking-and-word-synchronization)
3. [The 32-Bit Word](#3-the-32-bit-word)
   - 3.1 [Word Structure](#31-word-structure)
   - 3.2 [Transmission Order](#32-transmission-order)
4. [Labels — The Parameter Identification System](#4-labels--the-parameter-identification-system)
   - 4.1 [Label Code](#41-label-code)
   - 4.2 [The Reversed-Label Convention](#42-the-reversed-label-convention)
   - 4.3 [Equipment ID](#43-equipment-id)
   - 4.4 [Source/Destination Identifier (SDI)](#44-sourcedestination-identifier-sdi)
5. [Data Types](#5-data-types)
   - 5.1 [BNR — Binary Numeric Data](#51-bnr--binary-numeric-data)
   - 5.2 [BCD — Binary Coded Decimal](#52-bcd--binary-coded-decimal)
   - 5.3 [Discrete Words](#53-discrete-words)
   - 5.4 [Maintenance Data](#54-maintenance-data)
   - 5.5 [ISO Alphabet No. 5 (AIM) Data](#55-iso-alphabet-no-5-aim-data)
6. [Sign/Status Matrix (SSM)](#6-signstatus-matrix-ssm)
7. [Parity](#7-parity)
8. [The Broadcast Stream — How Data Flows](#8-the-broadcast-stream--how-data-flows)
   - 8.1 [Open-Loop Transmission](#81-open-loop-transmission)
   - 8.2 [Update Rates and Timing](#82-update-rates-and-timing)
   - 8.3 [Multiple Labels on One Bus](#83-multiple-labels-on-one-bus)
9. [File Data Transfer (Part 3 Overview)](#9-file-data-transfer-part-3-overview)
10. [Worked Examples](#10-worked-examples)
    - 10.1 [BNR: Baro-corrected Altitude (Label 203)](#101-bnr-baro-corrected-altitude-label-203)
    - 10.2 [Discrete: Gear and Flap Status (Label 270)](#102-discrete-gear-and-flap-status-label-270)
    - 10.3 [BCD: Selected VOR Frequency (Label 104)](#103-bcd-selected-vor-frequency-label-104)
11. [Quick Reference](#11-quick-reference)

---

## 1. What Is ARINC 429?

ARINC 429, officially titled **"Mark 33 Digital Information Transfer System (DITS)"**, is the most widely used data bus standard in commercial aviation. It was adopted by the Airlines Electronic Engineering Committee (AEEC) in July 1977 and has since been mandated or recommended for inter-system communications in virtually every commercial aircraft certified after that period.

The standard defines how avionics Line Replaceable Units (LRUs) — such as Air Data Computers, Inertial Reference Systems, Flight Management Systems, and navigation radios — exchange digital data with each other. Its primary design goals are:

- **Interchangeability** — any equipment from any manufacturer that complies with the standard can connect to and communicate over an ARINC 429 bus.
- **Simplicity and integrity** — a unidirectional, electrically robust design that minimizes the chance of data corruption.
- **Standardized parameter definitions** — a common dictionary of what each data word means, so that a sink does not need proprietary knowledge to interpret a source's output.

### The Three Parts of the Specification

ARINC 429 is divided into three independent parts, each covering a distinct aspect of the standard:

| Part | Latest Version | Title | What It Covers |
|------|---------------|--------|----------------|
| **Part 1** | 429P1-17 | Functional Description, Electrical Interface, Label Assignments and Word Formats | Physical bus, voltage levels, bit encoding, word structure, label assignments, all data type definitions (BNR, BCD, Discrete, AIM), and data standards table |
| **Part 2** | 429P2-16 | Discrete Word Data Standards | A comprehensive index of all standardized discrete word bit assignments, organized by label and equipment identifier |
| **Part 3** | 429P3-18 | File Data Transfer Techniques | Protocols for transferring bulk binary data (files) between LRUs: the Williamsburg bit-oriented protocol (Version 1) and the MAC-based Version 3 protocol |

This introduction focuses primarily on Part 1 — the physical layer, word structure, labels, and data types. Part 3 is briefly introduced at the end.

---

## 2. The Physical Layer

### 2.1 Bus Topology

An ARINC 429 bus consists of a **single twisted and shielded pair of wires**. The architecture is strictly **unidirectional**: one transmitter (source) drives the bus, and up to **20 receivers (sinks)** may be connected to it.

```
┌─────────────┐        ┌─────────────┐
│   SOURCE    │════════│   SINK 1    │
│  (Transmit) │   ║    └─────────────┘
│             │   ║    ┌─────────────┐
└─────────────┘   ╠════│   SINK 2    │
                  ║    └─────────────┘
                  ║    ┌─────────────┐
                  ╚════│   SINK N    │ (max 20)
                       └─────────────┘
```

**Bidirectional communication requires two separate bus pairs** — one for each direction. There is no mechanism for a sink to acknowledge or respond on the same wire pair it receives on.

The cable shields are grounded at both ends (at the rack connector) and at all production breaks. The transmitter output impedance is **75 ± 5 Ω** (balanced, split equally between the two wires), providing an approximate match to the characteristic impedance of typical avionics twisted-pair cable.

No more than 20 receivers should be connected to a single bus. Each receiver must incorporate isolation provisions to ensure that any single receiver fault does not disrupt the bus or the other receivers.

### 2.2 Modulation and Voltage Levels

ARINC 429 uses **Return-to-Zero (RZ) bipolar modulation**, also called tri-level modulation. Each bit interval has a state transition from a zero-voltage null back to zero before the next bit begins. This creates three possible states on the bus:

| State | Transmitter Output (open circuit) | Receiver Input (with load) |
|-------|-----------------------------------|---------------------------|
| **HI** | +7.25 V to +11.0 V | +6.5 V to +13.0 V |
| **NULL** | +0.5 V to −0.5 V | +2.5 V to −2.5 V |
| **LO** | −7.25 V to −11.0 V | −6.5 V to −13.0 V |

The bit encoding rules are:

- A **HI** state transitioning back to **NULL** within the same bit interval = logic **`1`**
- A **LO** state transitioning back to **NULL** within the same bit interval = logic **`0`**

```
Bit:       1           0           1           0
          ┌───┐                   ┌───┐
HI  ──────┘   └───────────────────┘   └──────────
NULL ─────────────┐   ┌──────────────────────────
LO               └───┘
```

The RZ characteristic serves two purposes: it provides an inherent clock signal in the data stream (self-clocking), and it allows easy detection of the inter-word gap.

### 2.3 Bit Rates

ARINC 429 supports two nominal bit rates. A given bus uses only one rate — **high-speed and low-speed words may not be interleaved on the same bus.**

| Mode | Bit Rate | Typical Use |
|------|----------|-------------|
| **High Speed** | 100 kbps ± 1% | Flight-critical data: ADC, IRS, FMS |
| **Low Speed** | 12.0 – 14.5 kbps (± 1% of selected rate) | Less time-critical data: radios, cabin systems |

At 100 kbps, a 32-bit word takes **320 µs** to transmit. With a minimum 4-bit gap between words, the maximum word rate is approximately **2,500 words/second** (though in practice fewer, as most words are repeated at intervals well below this rate).

### 2.4 Clocking and Word Synchronization

There is **no separate clock line**. The clock is recovered from the data signal itself: every HI or LO transition from NULL marks the start of a bit interval. This is a fundamental advantage of RZ modulation — the receiver can synchronize on the incoming data without any additional wiring.

**Word synchronization** is achieved by detecting the **inter-word gap**: a period of at least **4 bit times** during which the bus is in the NULL state between the last bit of one word and the first bit of the next. When a receiver detects a transition out of a NULL gap that lasted at least 4 bit times, it knows the next 32 bits form a new word, and it begins collecting them starting from bit 1.

```
    Word N (32 bits)           Gap          Word N+1 (32 bits)
  ┌─────────────────────┐  ≥4 bit times  ┌─────────────────────┐
  │ b1 b2 b3 ... b31 b32│  NULL NULL ... │ b1 b2 b3 ... b31 b32│
  └─────────────────────┘               └─────────────────────┘
```

---

## 3. The 32-Bit Word

Every ARINC 429 transmission unit is a **32-bit word**. There are no variable-length messages for standard broadcast data — every word carries exactly 32 bits, organized into fixed fields.

### 3.1 Word Structure

```
 Bit: 32  31  30  29  28–11        10   9    8–1
      ┌───┬───┬───┬───┬──────────┬────┬────┬────────┐
      │ P │ S │ S │ S │   DATA   │ D  │ D  │ LABEL  │
      │ A │ S │ S │ S │ (up to   │ I  │ I  │ (8 bit)│
      │ R │ M │ M │ M │ 19 bits) │    │    │        │
      └───┴───┴───┴───┴──────────┴────┴────┴────────┘
         ↑   ↑       ↑              ↑        ↑
       Parity SSM  Sign/Data       SDI      Label
```

| Bits | Field | Size | Description |
|------|-------|------|-------------|
| **1 – 8** | Label | 8 bits | Parameter identifier, expressed as a 3-digit octal number |
| **9 – 10** | SDI | 2 bits | Source/Destination Identifier — identifies the LRU installation number |
| **11 – 29** | Data | 19 bits | The parameter value; exact layout depends on the data type |
| **30 – 31** | SSM | 2 bits | Sign/Status Matrix — encodes hardware status and data validity |
| **32** | Parity | 1 bit | Odd parity over bits 1–31 |

> **Note for BNR words:** Bit 29 is the **sign bit** (part of the extended SSM field for BNR). The magnitude data therefore occupies bits 11–28, giving a maximum of 18 data bits for signed BNR, or bits 11–29 for unsigned BNR.

### 3.2 Transmission Order

Bits are transmitted **Least Significant Bit (LSB) first**. This means:

- **Bit 1** is transmitted first and is the LSB of the 32-bit word.
- **Bit 32** is transmitted last and is the MSB of the 32-bit word.

The label field (bits 1–8) is transmitted with the label's MSB in bit 1 (the first-transmitted position). This produces the "reversed label" convention described in Section 4.2.

For multi-character fields (BCD or ISO Alphabet data), the Least Significant Character is transmitted first.

---

## 4. Labels — The Parameter Identification System

### 4.1 Label Code

The **label** is the fundamental identifier of what data a word carries. It occupies bits 1–8 of every word and is expressed as a **3-digit octal number** (000₈ through 377₈), giving 256 possible labels.

Each label code is assigned to a specific parameter type in Attachment 1-1 of Part 1. A few well-known examples:

| Label (Octal) | Parameter | Typical Source Equipment |
|---------------|-----------|--------------------------|
| 101 | Selected Heading | AFCS / FCU |
| 102 | Selected Course | FMS / AFCS |
| 103 | Selected Altitude | AFCS / FCU |
| 104 | Selected VHF Frequency | Radio Tuning |
| 203 | Baro-corrected Altitude | Air Data Computer (ADC) |
| 206 | Computed Airspeed | Air Data Computer (ADC) |
| 307 | Roll Rate | Inertial Reference System (IRS) |
| 310 | Latitude | Inertial Reference / GPS |
| 311 | Longitude | Inertial Reference / GPS |
| 312 | Ground Speed | IRS / FMS |
| 314 | True Heading | IRS / AHRS |
| 320 | Wind Speed | FMS / ADC |
| 335 | Track Angle Rate | IRS / AHRS / FMS |
| 270 | Discrete Data #1 | Various |
| 271 | Discrete Data #2 | Various |
| 350 | Maintenance Data #1 | Various |
| 377 | Equipment Identifier Word | Any LRU |

Labels are standardized to ensure interoperability. A manufacturer who needs a label not already defined in Attachment 1-1 must coordinate with the AEEC before using it — arbitrary assignment is not permitted for unit-interchangeable equipment.

### 4.2 The Reversed-Label Convention

This is one of the most common points of confusion for new ARINC 429 developers.

The specification states that in the transmitted word, **bit 1 (the first bit on the wire) is the MSB of the label**. Because the rest of the word uses normal LSB-first ordering, the label byte appears bit-reversed in memory compared to its octal value.

**Practical consequence:** If you read the first byte of a received 32-bit word as a standard integer, the label byte value you obtain is the **bit-reverse** of the standard octal label.

For example, label **203₈** = **131₁₀** = **`1000 0011`₂**.

When stored in a 32-bit integer (where bit 1 is the integer's LSB), the label occupies integer bits 0–7. Its bit pattern in the integer is `1100 0001` = **193₁₀** = **`0xC1`**. To recover the standard octal label, you reverse those 8 bits: `1100 0001` → `1000 0011` = **131₁₀** = **203₈**.

```
Standard octal label 203:   1 0 0 0  0 0 1 1  (MSB left, = 0x83)
As stored in the integer:   1 1 0 0  0 0 0 1  (bit 0 of integer is first on wire)
                            ↑                ↑
                         first on wire    last of label
```

**In software, always bit-reverse the label byte before comparing it to a known octal label value.**

### 4.3 Equipment ID

The **Equipment ID** (also called the equipment identifier or source ID) is a hexadecimal code that identifies the type of "black box" (LRU) transmitting the data. It is the second component of the full 6-character label: a 3-digit octal label code followed by a 3-digit hex equipment code (e.g., `203 / 002` for baro-corrected altitude from a specific Air Data Computer type).

The equipment ID is defined externally (in ARINC 700-series equipment characteristics) and is not encoded in the ARINC 429 word itself. It is an administrative designation used to disambiguate parameters when two different equipment types share the same octal label code. It may optionally be broadcast by the LRU using the special **Equipment Identifier Word** at label 377₈.

### 4.4 Source/Destination Identifier (SDI)

Bits 9 and 10 provide a 2-bit **Source/Destination Identifier**. This field is used in aircraft with multiple instances of the same sensor — for example, three Inertial Reference Systems (IRS 1, IRS 2, IRS 3).

| Bit 10 | Bit 9 | Meaning |
|--------|-------|---------|
| 0 | 0 | All-call (word applies to all installations) |
| 0 | 1 | Installation No. 1 |
| 1 | 0 | Installation No. 2 |
| 1 | 1 | Installation No. 3 |

A **source** encodes its own aircraft installation number in the SDI field. A **sink** should accept words that match its own installation number and also words with code `00` (all-call). A word with `SDI = 01` from IRS 1 and a word with `SDI = 02` from IRS 2 carry the same label but are treated as distinct parameters.

> When SDI is not used, bits 9 and 10 should contain either binary zeros or valid data bits that extend the data field's resolution.

A sink that has both input and output ports on ARINC 429 (a "source and sink") must both decode incoming SDI bits and encode the correct SDI on its outputs.

---

## 5. Data Types

ARINC 429 defines several data types, each using the 19-bit data field (bits 11–29) differently. The data type of a given label is defined in Attachment 2 of Part 1. The five principal types are:

### 5.1 BNR — Binary Numeric Data

BNR (Binary) is the primary data type for continuously varying parameters such as altitude, airspeed, heading, latitude, longitude, and rates. It uses **two's complement fractional notation**.

**Word layout for signed BNR:**

```
 Bit: 32  31  30  29  28  27  26  ...  12  11   10   9   8–1
      ┌───┬───┬───┬───┬───┬───────────────┬────┬────┬────────┐
      │ P │SM │SM │SGN│ 0 │  DATA MAGNITUDE (MSB → LSB)  │SDI │LABEL│
      └───┴───┴───┴───┴───┴───────────────┴────┴────┴────────┘
              ↑       ↑   ↑
           Status   Sign  MSB (if 17 sig. bits, this bit is 0)
```

| Field | Bits | Description |
|-------|------|-------------|
| Label | 1–8 | Parameter label code (octal) |
| SDI | 9–10 | Source/Destination Identifier |
| Data magnitude | 11–28 | Up to 18 bits of unsigned magnitude (LSB = resolution increment) |
| Sign bit | 29 | 0 = Plus / North / East / Right / To / Above; 1 = Minus / South / West / Left / From / Below |
| SSM status | 30–31 | Hardware and data validity status (see Section 6) |
| Parity | 32 | Odd parity |

**Encoding rules:**
- The MSB of the data field represents **half the maximum scale value**.
- Each successive lower bit represents half the value of the bit above it (binary fraction series).
- The LSB equals the resolution.
- The range covered is 0 to (2ⁿ − 1) × resolution, where n = number of significant bits.
- Negative values are encoded as two's complement, with the sign annunciated in bit 29.

**Example — Altitude:**
- Range: ±131,072 ft; significant bits: 17; resolution: 1 ft
- Bit 11 = 1 ft, bit 12 = 2 ft, bit 13 = 4 ft, ..., bit 27 = 65,536 ft
- Bit 29 = 0 → positive (above sea level)

For angular data, the standard unit is **degrees ÷ 180°** (i.e., the range is ±1 semicircle = ±180°), which avoids discontinuities in the two's complement coding when angles wrap through 360°.

If fewer than 18 significant bits are required, the unused upper bits of the data field (below bit 29) are padded with zeros or, in some applications, used to extend the resolution beyond the specification minimum.

### 5.2 BCD — Binary Coded Decimal

BCD is used for parameters that are ultimately displayed to human operators in decimal form and where the natural representation is a decimal number — tuned radio frequencies, selected codes, etc.

Each decimal digit is encoded in **4 bits** using the numeric subset of ISO Alphabet No. 5 (i.e., standard BCD, `0000` = 0 through `1001` = 9). The most significant character is transmitted last (closest to bit 29), and the least significant character is transmitted first (closest to bit 11).

**Word layout for BCD:**

```
 Bit: 32  31  30  29–26  25–22  21–18  17–14  13–10   9   8–1
      ┌───┬───┬───┬──────┬──────┬──────┬──────┬──────┬───┬────────┐
      │ P │SM │SM │ D1   │  D2  │  D3  │  D4  │  D5  │SDI│ LABEL  │
      └───┴───┴───┴──────┴──────┴──────┴──────┴──────┴───┴────────┘
```

- **D1** (bits 29–26) — most significant digit (max value 7, since bit 29 is the sign/MSB)
- **D2–D5** — successive digits (max value 9 each)
- Some words use fewer than 5 digits; unused positions carry zeros
- The maximum decimal value of the most significant digit (D1) is **7** (not 9), because bit 29 is shared with the sign/status function

**SSM for BCD:**

| Bit 31 | Bit 30 | Meaning |
|--------|--------|---------|
| 0 | 0 | Plus (+), North, East, Right, To, Above |
| 0 | 1 | Minus (−), South, West, Left, From, Below |
| 1 | 0 | No Computed Data |
| 1 | 1 | Functional Test |

> Unlike BNR, there is **no "Failure Warning" SSM code for BCD**. When a failure would make a BCD word unreliable, the source stops transmitting that word entirely rather than flagging it invalid.

### 5.3 Discrete Words

Discrete words carry **boolean (on/off) information** — switch positions, gear/flap states, fault flags, mode annunciations, and similar binary signals. Each bit in the data field (bits 11–29) is an independently defined discrete.

**Word layout:**

```
 Bit: 32  31  30  29  28  27  26  ...  12  11   10   9   8–1
      ┌───┬───┬───┬───┬───┬───┬──────────┬────┬────┬────────┐
      │ P │SM │SM │ D │ D │ D │   ...    │ D  │ D  │ LABEL  │
      └───┴───┴───┴───┴───┴───┴──────────┴────┴────┴────────┘
                  ↑                         ↑
             bit 29 =                  bit 11 =
           first discrete from top    first from bottom
```

- Bits 11–29 are assigned one-by-one to individual discrete parameters
- The specification recommends filling from bit 11 upward (starting at the LSB end) when assigning discretes within a numeric word
- Labels 270₈ through 276₈ are reserved as **general-purpose discrete labels**; other labels are dedicated to specific equipment

**SSM for discrete words:**

| Bit 31 | Bit 30 | Meaning |
|--------|--------|---------|
| 0 | 0 | Verified Data, Normal Operation |
| 0 | 1 | No Computed Data |
| 1 | 0 | Functional Test |
| 1 | 1 | Failure Warning |

> **Important:** The "Normal Operation" and "Failure Warning" SSM codes are **swapped** compared to BNR. BNR uses `00` for Failure Warning and `11` for Normal, while Discrete uses `00` for Normal and `11` for Failure Warning. This is a common source of bugs — always consult the data type when interpreting SSM bits.

### 5.4 Maintenance Data

Maintenance (BITE) words use the same word structure as BNR, BCD, or Discrete data, but their content is reserved for Built-In Test Equipment information, fault summaries, and diagnostic data. They are not intended for normal operational use.

- **General-purpose maintenance labels:** 350₈ through 357₈
- Like discrete labels, they should be used in ascending order when multiple maintenance words are needed from one system
- Maintenance words may contain discrete, BCD, or BNR data but must not contain ISO Alphabet No. 5 messages
- The formatting rules (word layout, SSM) follow those of the corresponding BCD/BNR/Discrete formats they are modeled after

### 5.5 ISO Alphabet No. 5 (AIM) Data

For alpha-numeric text — ground station identifier codes, route identifiers, and similar messages — ARINC 429 supports **ISO Alphabet No. 5** encoding (equivalent to 7-bit ASCII). Each character uses all 7 bits of the ISO Alphabet No. 5 code.

The word structure for ISO/AIM data differs from numeric data in that bits 9 and 10 are **not available for SDI** — they are part of the character field. The word carries:

- Bits 1–8: Label
- Bits 9–29: Three 7-bit ISO characters (21 bits)
- Bits 30–31: SSM
- Bit 32: Parity

ISO/AIM data is used for short text strings and identification codes. Longer text transfers are handled by the file data transfer protocol defined in Part 3.

---

## 6. Sign/Status Matrix (SSM)

The Sign/Status Matrix occupies bits 30 and 31 of every word (and additionally bit 29 in BNR words). It serves two related functions:

1. **Hardware status** — reports whether the transmitting LRU is operating normally, in test, or has detected a failure.
2. **Data validity** — indicates whether the data in the word is reliable and should be used by the sink.

The SSM encoding differs between word types. The tables below summarize all cases.

### BNR SSM (bits 30–31 = status; bit 29 = sign)

| Bit 31 | Bit 30 | Status Meaning | Action for Sink |
|--------|--------|----------------|-----------------|
| 0 | 0 | **Failure Warning** — source has detected a failure affecting this word | Discard data; flag failure |
| 0 | 1 | **No Computed Data** — source cannot compute a reliable value (not a failure) | Discard data; flagging optional |
| 1 | 0 | **Functional Test** — source is executing a self-test; data is test data | Discard data; do not display |
| 1 | 1 | **Normal Operation** | Data is valid; use normally |

| Bit 29 | Sign Meaning |
|--------|-------------|
| 0 | Plus, North, East, Right, To, Above |
| 1 | Minus, South, West, Left, From, Below |

A functional test produces 1/8 of the positive full-scale value as output unless specified otherwise in the relevant equipment characteristic.

### BCD SSM (bits 30–31 = sign and status combined)

| Bit 31 | Bit 30 | Meaning |
|--------|--------|---------|
| 0 | 0 | Plus (+), North, East, Right, To, Above — Normal Operation |
| 0 | 1 | Minus (−), South, West, Left, From, Below — Normal Operation |
| 1 | 0 | No Computed Data |
| 1 | 1 | Functional Test |

**Failure:** The word is not transmitted (the source stops outputting it).

### Discrete SSM (bits 30–31)

| Bit 31 | Bit 30 | Meaning | Action for Sink |
|--------|--------|---------|-----------------|
| 0 | 0 | **Verified Data, Normal Operation** | Data is valid; use normally |
| 0 | 1 | **No Computed Data** | Discard data |
| 1 | 0 | **Functional Test** | Discard data |
| 1 | 1 | **Failure Warning** | Discard data; flag failure |

### Priority when multiple conditions exist

When more than one reportable condition is present simultaneously, the condition with the highest priority is encoded:

| Priority | Condition |
|----------|-----------|
| 1 (highest) | Failure Warning |
| 2 | No Computed Data |
| 3 | Functional Test |
| 4 (lowest) | Normal Operation |

### Degraded Accuracy (BNR only)

Some avionics systems can detect a sensor degradation that results in reduced (but not failed) accuracy. For BNR words with no more than 17 significant data bits, **bit 11** may be used as an accuracy flag when the SSM shows Normal Operation:

| Bit 11 | Meaning |
|--------|---------|
| 0 | Nominal Accuracy |
| 1 | Degraded Accuracy |

---

## 7. Parity

Bit 32 is an **odd parity bit** computed over bits 1–31 of the word. The parity bit is set such that the total number of `1`s across all 32 bits is **odd**.

Receivers may check parity to detect single-bit transmission errors. ARINC 429 does not define an error correction mechanism — the twisted shielded wire medium is considered reliable enough that uncorrectable errors are rare, and data reasonableness checks (range checks, rate-of-change checks) by the sink are considered sufficient for any residual errors.

**Example:** If bits 1–31 contain a total of 12 ones (even), bit 32 is set to `1` to make the total 13 (odd). If bits 1–31 contain 9 ones (odd), bit 32 is `0`.

---

## 8. The Broadcast Stream — How Data Flows

### 8.1 Open-Loop Transmission

ARINC 429 is a **broadcast, open-loop** system. The source transmits data on a predetermined schedule, completely independently of whether any sink is receiving it. Sinks are **not required to acknowledge** reception. This design philosophy prioritizes simplicity and fault isolation: a failed receiver cannot disrupt the transmitter or affect other receivers.

Each sink monitors the bus continuously and filters incoming words by label (and, if relevant, by SDI). When a word with a label of interest arrives, the sink latches the data and discards all other words.

### 8.2 Update Rates and Timing

Every parameter carried on an ARINC 429 bus has a defined **minimum** and **maximum transmit interval** specified in Attachment 2 of Part 1. The source must transmit each word at least once in the maximum interval and no more frequently than the minimum interval.

Typical update rates:

| Parameter Type | Example | Typical Max Interval |
|----------------|---------|---------------------|
| Flight-critical analog data | Airspeed, altitude | 10 – 100 ms |
| Attitude and inertial | Roll, pitch, heading | 10 – 50 ms |
| Navigation position | Latitude, longitude | 100 – 200 ms |
| Radio selection | Tuned frequency | 100 – 500 ms |
| Slow-changing or non-critical | Fuel quantity, temperatures | 500 – 1,000 ms |

A word with multiple SDI codes (e.g., four IRS installations, each with a unique SDI) must be transmitted once per SDI code per interval — effectively four separate items on the bus.

> **Sinks must not depend on every word being present at the minimum interval.** They should implement timeout logic: if a label has not been received within the maximum transmit interval, the data should be flagged as stale or invalid.

### 8.3 Multiple Labels on One Bus

Many different labels share the same physical bus, interleaved in time. The transmitter sends them one after another, cycling through all parameters at their respective rates. Higher-rate parameters appear more often in the stream; lower-rate parameters appear less often.

```
Time →
┌────┬────┬────┬────┬────┬────┬────┬────┬────┬────┬────┐
│203 │206 │314 │310 │311 │203 │206 │314 │270 │203 │206 │  ...
└────┴────┴────┴────┴────┴────┴────┴────┴────┴────┴────┘
  ↑    ↑    ↑    ↑    ↑    ↑    ↑    ↑    ↑
  Alt  IAS  Hdg  Lat  Lon  Alt  IAS  Hdg  Disc
(10ms)(10ms)(50ms)(100ms)(100ms)
```

Each sink reads the entire bus stream and silently discards every word that does not match a label it is interested in. The bus is entirely passive from the sink's perspective — connecting or disconnecting a sink has no effect on the transmitter or other sinks.

---

## 9. File Data Transfer (Part 3 Overview)

The standard broadcast mechanism described above is designed for periodic data — values that must be refreshed continuously. ARINC 429 Part 3 defines a separate layer for transferring **aperiodic binary files**: large blocks of data such as navigation databases, software loads, configuration files, or ACARS messages.

### Key Differences from Broadcast Data

| Characteristic | Broadcast Data (Part 1/2) | File Transfer (Part 3) |
|----------------|--------------------------|----------------------|
| Direction | Unidirectional (one source) | Point-to-point (bidirectional using two buses) |
| Acknowledgment | None (open-loop) | ACK/NAK protocol |
| Data unit | 32-bit word | Link Data Unit (LDU): multiple words |
| Addressing | Octal label | System Address Label (SAL) |
| Use | Periodic parameters | Bulk file transfers |

### Williamsburg Protocol (Version 1)

The basic exchange sequence:

```
Sender                           Receiver
   │─── Request To Send (RTS) ──────→│
   │←── Clear To Send (CTS) ─────────│  (or NCTS / BUSY if not ready)
   │─── Start Of Transmission (SOT) →│
   │─── Data words ──────────────────→│
   │─── End Of Transmission (EOT) ──→│  (includes 16-bit CRC)
   │←── ACK (or NAK) ────────────────│
```

Data is organized into **Link Data Units (LDUs)**, which are independently acknowledged. The protocol uses **System Address Labels (SALs)** in place of ordinary octal labels to distinguish file transfer words from normal broadcast words on the same bus.

---

## 10. Worked Examples

### 10.1 BNR: Baro-corrected Altitude (Label 203)

**Scenario:** An Air Data Computer transmits its baro-corrected altitude. The aircraft is at **35,000 ft** above sea level. SDI = 01 (installation 1). System functioning normally.

**Data standards:**
- Label: `203` (octal), Data type: BNR, Range: ±131,072 ft, Significant bits: 17, Resolution: 1 ft

**Encoding 35,000 ft** (17-bit binary = `0 1000 1000 0101 1000`):

| Bit | Value | Contribution | Cumulative |
|-----|-------|-------------|------------|
| 27 (MSB) | 0 | 0 ft | 0 |
| 26 | 1 | 32,768 ft | 32,768 |
| 22 | 1 | 2,048 ft | 34,816 |
| 18 | 1 | 128 ft | 34,944 |
| 16 | 1 | 32 ft | 34,976 |
| 15 | 1 | 16 ft | 34,992 |
| 14 | 1 | 8 ft | **35,000 ft** ✓ |

**Complete 32-bit word (bit 1 → bit 32):**

```
1000 0011 | 10 | 00011101000100010 | 0 | 0 | 11 | 1
  Label    SDI         Data          pad sign SSM  P
```

**Decoding:** A sink receiving this word reads label = `203₈` → baro-corrected altitude, SDI = `01` → installation 1, SSM = `11` → Normal Operation (valid), sign bit 29 = `0` → positive, data bits = 35,000 ft.

---

### 10.2 Discrete: Gear and Flap Status (Label 270)

**Scenario:** An aircraft systems computer broadcasts its discrete status word at label 270₈.

| Bit | Assignment | State | Value |
|-----|-----------|-------|-------|
| 11 | Nose gear down-and-locked | YES | 1 |
| 12 | Left main gear down-and-locked | YES | 1 |
| 13 | Right main gear down-and-locked | YES | 1 |
| 14 | Gear in transit | NO | 0 |
| 16 | Flaps at landing position | YES | 1 |
| 30–31 | SSM | Normal Operation | 0 0 |

**Decoding:** A receiving FMS reads label `270₈` → Discrete Data #1, SSM `00` → Verified Normal, then reads individual bits to determine each discrete state.

---

### 10.3 BCD: Selected VOR Frequency (Label 104)

**Scenario:** A Radio Management Panel broadcasts the selected VOR frequency **114.20 MHz** at label 104₈.

**BCD encoding of 114.20:**

| Digit | Decimal | BCD (4-bit) | Bits |
|-------|---------|-------------|------|
| 1 (×100 MHz) | 1 | 0001 | 29–26 (D1) |
| 1 (×10 MHz) | 1 | 0001 | 25–22 (D2) |
| 4 (×1 MHz) | 4 | 0100 | 21–18 (D3) |
| 2 (×0.1 MHz) | 2 | 0010 | 17–14 (D4) |
| 0 (×0.01 MHz) | 0 | 0000 | 13–10 (D5) |

**Decoding:** A sink assembles the BCD digits from bits 29 → 10 and reads: `1.1.4.2.0` MHz → **114.20 MHz**. SSM `00` = Plus / Normal Operation confirms the frequency is valid.

---

## 11. Quick Reference

### Word Field Summary

| Bits | Field | Notes |
|------|-------|-------|
| 1–8 | Label | 3-digit octal; bit 1 = MSB of label on wire (reversed in memory) |
| 9–10 | SDI | Source/Destination ID; may be repurposed as data bits |
| 11–28 | Data (magnitude) | BNR: unsigned magnitude; BCD: packed digits; Discrete: individual flags |
| 29 | Sign (BNR) / Data (BCD/Discrete) | BNR: 0=+, 1=−; for BCD/Discrete this is the MSB of the data field |
| 30–31 | SSM | Status (BNR/Discrete) or Sign+Status (BCD) |
| 32 | Parity | Odd parity over bits 1–31 |

### SSM Encoding Comparison

| Code (Bits 31:30) | BNR | BCD | Discrete |
|-------------------|-----|-----|----------|
| `00` | **Failure Warning** | Plus / Normal | **Normal Operation** |
| `01` | No Computed Data | Minus / Normal | No Computed Data |
| `10` | Functional Test | No Computed Data | Functional Test |
| `11` | **Normal Operation** | Functional Test | **Failure Warning** |

> BNR and Discrete have opposite meanings for codes `00` and `11`. Never assume SSM encoding without knowing the word type.

### Data Type Summary

| Type | Bits Used | Encoding | Best For |
|------|-----------|----------|---------|
| BNR | 11–28 (data) + 29 (sign) | Two's complement fractional binary | Continuously varying measurements |
| BCD | 11–29 (packed digits) | 4 bits/digit, ISO Alphabet #5 | Human-readable decimal values |
| Discrete | 11–29 (individual bits) | Per-bit boolean flags | Switch states, fault flags, modes |
| Maintenance | Same as BNR/BCD/Discrete | Per parameter definition | BITE and diagnostic data |
| ISO / AIM | 9–29 (three 7-bit chars) | ISO Alphabet No. 5 | Short text strings, ident codes |

### Bus Parameters

| Parameter | Value |
|-----------|-------|
| Wire type | Single twisted shielded pair |
| Topology | Unidirectional, one transmitter |
| Max receivers | 20 |
| Modulation | RZ bipolar, tri-level |
| HI voltage (Tx, open circuit) | +7.25 V to +11.0 V |
| LO voltage (Tx, open circuit) | −7.25 V to −11.0 V |
| NULL voltage (Tx, open circuit) | +0.5 V to −0.5 V |
| Transmitter output impedance | 75 Ω ± 5 Ω |
| High-speed bit rate | 100 kbps ± 1% |
| Low-speed bit rate | 12.0 – 14.5 kbps |
| Word length | 32 bits |
| Inter-word gap | ≥ 4 bit times (NULL) |
| Logic `1` | HI → NULL within same bit interval |
| Logic `0` | LO → NULL within same bit interval |

---

## See Also

- [Standard Labels Reference](arinc-standard-labels) — Full label code table (ADC, IRS, FCU, and more)
- [Equipment File Format](arinc-equipment-file-format) — How to configure labels in Aviologic equipment files
- [Logic API Reference](arinc-logic-api) — Python API for reading and writing ARINC 429 labels in logic files

