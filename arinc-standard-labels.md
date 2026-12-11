# ARINC 429 — Standard Label Reference

> **Notice:** This document has been compiled from multiple reference sources and general knowledge of the ARINC 429 standard. It is provided for informational and educational purposes only and is not a substitute for the official ARINC 429 specification documents. The author makes no warranty as to the accuracy, completeness, or fitness of this information for any particular purpose. Users are solely responsible for verifying that any information used in a design, implementation, or certification context conforms to the applicable official standards. The author shall not be held liable for any errors, omissions, or consequences arising from the use of this material.

> **Prerequisites:** This document assumes familiarity with ARINC 429 word structure, data types (BNR, BCD, Discrete), and the Sign/Status Matrix. See [What is ARINC 429?](arinc-intro) for a complete introduction.
>

---

## Table of Contents

1. [How to Use This Reference](#1-how-to-use-this-reference)
2. [Label Allocation Overview](#2-label-allocation-overview)
3. [Labels 000–077₈: Legacy BCD Navigation Data](#3-labels-000077₈-legacy-bcd-navigation-data)
   - 3.1 [IRS BCD Position and Navigation (010–016, 044)](#31-irs-bcd-position-and-navigation-010016-044)
   - 3.2 [Navigation Receiver Selection (024, 034, 035)](#32-navigation-receiver-selection-024-034-035)
4. [Labels 100–177₈: Flight Guidance and Radio Tuning](#4-labels-100177₈-flight-guidance-and-radio-tuning)
   - 4.1 [MCP / FCU Selected Values (101–106)](#41-mcp--fcu-selected-values-101106)
   - 4.2 [Other Labels in the 100–177₈ Range](#42-other-labels-in-the-100177₈-range)
5. [Labels 160–167₈: Radio Altimeter](#5-labels-160167₈-radio-altimeter)
6. [Labels 200–267₈: Air Data Computer (ADC)](#6-labels-200267₈-air-data-computer-adc)
   - 6.1 [DME Data (201–202)](#61-dme-data-201202)
   - 6.2 [Barometric Altitude (203–204, 220, 251–252)](#62-barometric-altitude-203204-220-251252)
   - 6.3 [Airspeed and Mach (205–207, 210)](#63-airspeed-and-mach-205207-210)
   - 6.4 [Temperature (211, 213)](#64-temperature-211-213)
   - 6.5 [Altitude Rate (212)](#65-altitude-rate-212)
   - 6.6 [Angle of Attack (221–223, 241)](#66-angle-of-attack-221223-241)
   - 6.7 [Pressure Parameters (215, 242, 246)](#67-pressure-parameters-215-242-246)
   - 6.8 [BCD Companion Labels (230–236)](#68-bcd-companion-labels-230236)
7. [Labels 270–276₈: General-Purpose Discrete Words](#7-labels-270276₈-general-purpose-discrete-words)
   - 7.1 [Structure and Conventions](#71-structure-and-conventions)
   - 7.2 [IRS Discrete Word 1 (Label 270) — Bit Assignment](#72-irs-discrete-word-1-label-270--bit-assignment)
   - 7.3 [ADC Discrete Word 1 (Label 270) — Bit Assignment](#73-adc-discrete-word-1-label-270--bit-assignment)
8. [Labels 300–367₈: IRS / AHRS / Navigation BNR](#8-labels-300367₈-irs--ahrs--navigation-bnr)
   - 8.1 [Position (310, 311)](#81-position-310-311)
   - 8.2 [Ground Velocity, Track, and Heading (312–317, 320)](#82-ground-velocity-track-and-heading-312317-320)
   - 8.3 [Flight Path and Drift (321–323)](#83-flight-path-and-drift-321323)
   - 8.4 [Attitude (324, 325)](#84-attitude-324-325)
   - 8.5 [Angular Rates (326–330, 335–337)](#85-angular-rates-326330-335337)
   - 8.6 [Body-Axis Accelerations (331–333)](#86-body-axis-accelerations-331333)
   - 8.7 [Inertial Vertical Data (360, 361, 365)](#87-inertial-vertical-data-360-361-365)
   - 8.8 [Navigation-Axis Accelerations and Velocities (362–364, 366–367)](#88-navigation-axis-accelerations-and-velocities-362364-366367)
9. [Labels 350–357₈: Maintenance Data](#9-labels-350357₈-maintenance-data)
10. [Labels 370–377₈: Special Labels](#10-labels-370377₈-special-labels)
    - 10.1 [Equipment Identifier Word (377)](#101-equipment-identifier-word-377)
11. [Master Label Index](#11-master-label-index)

---

## 1. How to Use This Reference

### Column Definitions

Each BNR parameter table uses the following columns:

| Column | Meaning |
|--------|---------|
| **Label** | 3-digit octal label code |
| **Parameter** | Descriptive name |
| **Sig Bits** | Number of magnitude bits (not including sign bit 29) |
| **Resolution** | Value represented by the LSB (bit 11) |
| **Full-Scale Range** | ± (2^Sig_Bits × Resolution) — the maximum encodable symmetric range |
| **Typical Range** | Operationally expected range (may be smaller than full-scale) |
| **Interval** | Minimum–maximum transmit interval in milliseconds |
| **Notes** | SDI usage, pad bits, or special considerations |

Each BCD parameter table uses:

| Column | Meaning |
|--------|---------|
| **Label** | 3-digit octal label code |
| **Parameter** | Descriptive name |
| **Digits** | BCD digit positions available (D1 max = 7; others max = 9) |
| **Resolution** | Physical quantity per unit of the least significant digit |
| **Range** | Maximum value representable |
| **Interval** | Minimum–maximum transmit interval in milliseconds |

### BNR Encoding Rules

- Bits 11–28: data magnitude, LSB at bit 11 (1 × resolution), MSB at bit (10 + Sig_Bits)
- Bit 29: sign (0 = Plus/North/East/Right/To/Above; 1 = Minus/South/West/Left/From/Below)
- Bits 30–31: SSM (11 = Normal Operation, 00 = Failure Warning, 01 = No Computed Data, 10 = Functional Test)
- Bit 32: odd parity
- When `SDI-as-data` is used, bits 9–10 carry the two LSBs of the magnitude instead of the installation number. This extends resolution to up to 20 magnitude bits.

### BCD Encoding Rules

- D1 occupies bits 29–26 (4 bits; maximum digit value = 7 because bit 29 is the sign/overflow bit)
- D2 occupies bits 25–22; D3 bits 21–18; D4 bits 17–14; D5 bits 13–10
- SSM encodes polarity (00 = positive/North/East; 01 = negative/South/West) and status (10 = No Computed Data; 11 = Functional Test)
- Failure is signalled by stopping transmission of the word (no Failure Warning SSM code for BCD)

> **Sign convention for angular data:** Heading and track angles are always transmitted as unsigned BCD values in the range 0.0° to 359.9°. Latitude and longitude use the SSM North/South and East/West encoding, respectively.

---

## 2. Label Allocation Overview

ARINC 429 Part 1, Attachment 1-1, partitions the 256 possible label codes (000₈–377₈) into functional groups. The table below summarises the allocation.

| Octal Range | Decimal | Description | Primary Source Equipment |
|-------------|---------|-------------|--------------------------|
| 000–007 | 0–7 | Not assigned (reserved) | — |
| 010–077 | 8–63 | Navigation and flight data, primarily BCD | IRS, GPS, FMS |
| 100–177 | 64–127 | Flight guidance, radio tuning, and control selections | AFCS / FCU / Radio Management |
| 200–267 | 128–183 | Computed air data and navigation sensor outputs | ADC, DME, ILS, VOR |
| 270–276 | 184–190 | General-purpose discrete words | All LRU types |
| 277 | 191 | Unassigned |  |
| 300–367 | 192–247 | Inertial reference, attitude, and navigation BNR | IRS, AHRS, GPS, FMS |
| 350–357 | 232–239 | General-purpose maintenance (BITE) data | All LRU types |
| 360–367 | 240–247 | Inertial rates and velocities | IRS |
| 370–376 | 248–254 | Unassigned / equipment-specific | — |
| 377 | 255 | Equipment Identifier Word | Any LRU |

> **Note:** The ranges 270–276₈ and 350–357₈ overlap conceptually with the surrounding numeric ranges. Equipment manufacturers assign discrete or maintenance words within those sub-ranges independently, so always consult the equipment's ARINC Interface Control Document (ICD) for the exact bit assignments for a specific LRU.

---

## 3. Labels 000–077₈: Legacy BCD Navigation Data

The lower label range (000₈–077₈) is dominated by **BCD-encoded navigation parameters** originally standardised for early inertial navigation systems and navigation receivers. Many of these parameters have been superseded for precision computation by the higher-resolution BNR equivalents in the 300₈–367₈ range, but they remain in service for:

- Legacy display systems and flight instruments that accept only BCD position or heading data
- Backup or annunciation paths where human-readable decimal resolution is sufficient
- Cross-checking and reasonableness monitoring

### 3.1 IRS BCD Position and Navigation (010–016, 044)

These labels are outputs of the Inertial Reference System (IRS) and provide BCD-encoded position, heading, and wind data. The same physical quantities are also available in higher-precision BNR form in the 300₈–367₈ range (see Section 8).

| Label | Parameter | Digits | Res | Range | Interval (ms) | Notes |
|-------|-----------|--------|-----|-------|--------------|-------|
| **010** | Latitude (BCD) | 5 (D1 max 3) | 1° | 0–90° | 250–500 | SSM: N (00) / S (01); D1 limited to 0–9 in degree field |
| **011** | Longitude (BCD) | 5 (D1 max 3) | 1° | 0–180° | 250–500 | SSM: E (00) / W (01) |
| **012** | Ground Speed (BCD) | 4 (D1 max 7) | 1 kt | 0–799 kt | 250–500 | — |
| **013** | True Track Angle (BCD) | 4 (D1 max 3) | 1° | 0–359° | 250–500 | Positive sense: 0–360° clockwise |
| **014** | Magnetic Heading (BCD) | 4 (D1 max 3) | 1° | 0–359° | 168–333 | — |
| **015** | Wind Speed (BCD) | 3 (D1 max 7) | 1 kt | 0–799 kt | 250–500 | — |
| **016** | Wind Direction (BCD) | 3 (D1 max 3) | 1° | 0–359° | 250–500 | True wind direction, from |
| **044** | True Heading (BCD) | 4 (D1 max 3) | 1° | 0–359° | 250–500 | — |

**Relationship to BNR equivalents:**

| BCD Label | BNR Equivalent | BNR Resolution | Improvement Factor |
|-----------|----------------|----------------|--------------------|
| 010 (Latitude) | 310 | ~1.72 × 10⁻⁴ ° | ~5,800× |
| 011 (Longitude) | 311 | ~1.72 × 10⁻⁴ ° | ~5,800× |
| 012 (Ground Speed) | 312 | 0.125 kt | 8× |
| 013 (True Track) | 313 | 0.0879° | 11× |
| 014 (Mag Heading) | 320 | 0.00549° | 182× |
| 015 (Wind Speed) | 315 | 3.12 kt | — (lower BNR resolution) |
| 016 (Wind Direction) | 316 | 0.703° | 1.4× |
| 044 (True Heading) | 314 | 0.00549° | 182× |

> **Implementation note:** The BCD position labels (010, 011) are typically used for display cross-checks and coarse monitoring only. All navigation computations should use the BNR labels 310 and 311, which provide sub-metre angular resolution.

---

### 3.2 Navigation Receiver Selection (024, 034, 035)

These labels carry tuned frequencies and selected courses output by VHF Navigation (VOR/ILS) and DME receivers.

| Label | Parameter | Digits | Res | Range | Interval (ms) | Notes |
|-------|-----------|--------|-----|-------|--------------|-------|
| **024** | Selected Course (VOR/ILS) | 3 (D1 max 3) | 1° | 0–359° | 167–333 | Output of navigation receiver — selected course/localiser inbound heading |
| **034** | VOR / ILS Tuned Frequency | 4 (D1 max 1) | 0.1 MHz | 108.0–117.9 MHz | 167–333 | Bit 14 pad: 1 = ILS frequency, 0 = VOR frequency |
| **034** | Baro Correction (ADC) | 5 (D1 max 7) | 1 mb | 0–79999 mb | 76–175 | **Same label, different equipment.** ADC uses label 034 for barometric setting (mb). Source equipment ID distinguishes context. |
| **035** | DME Tuned Frequency | 3 (D1 max 1) | 0.01 MHz | 0–9.99 MHz offset | 100–200 | Only the last 3 BCD digits of the paired VOR/ILS frequency; extra bits carry DME mode discretes (bits 11–18) |

**Label 034 — Important disambiguation:**

Label **034₈** is assigned to two entirely different parameters:

1. **VOR/ILS frequency** — output of VHF Nav receiver; 4-digit BCD encoding of the tuned frequency in 100 kHz steps (e.g., `1183` = 118.3 MHz).
2. **Barometric correction** — output of Air Data Computer; 5-digit BCD encoding of the set barometric pressure in millibars (e.g., `01013` = 1013 mb).

These words coexist on aircraft because they come from different source LRUs on different ARINC 429 buses. A system receiving label 034 must know which bus it is monitoring to interpret the data correctly. The Equipment Identifier Word (label 377₈) broadcast by the source LRU should be used to disambiguate if both bus outputs are aggregated.

**Label 035 — DME frequency encoding:**

The DME receiver echoes the channel it is tuned to. The BCD digits represent only the sub-MHz portion of the frequency paired with the selected VOR/ILS channel (108.00–117.95 MHz). The discrete bits within the word carry additional status:

| Bit | Function | Active State |
|-----|----------|-------------|
| 11–13 | DME Mode | — (3-bit mode code) |
| 14 | Station type | 1 = ILS-paired channel |
| 16 | BCD output flag | 1 = BCD digits present |
| 17 | Ident output | 1 = Ident audio being generated |
| 18 | 50 kHz sub-channel | 1 = .X5 MHz offset |

---

## 4. Labels 100–177₈: Flight Guidance and Radio Tuning

The 100₈–177₈ range primarily serves **flight guidance and control**. The most heavily standardised subset covers the Mode Control Panel (MCP) / Flight Control Unit (FCU) selected values that the Automatic Flight Control System (AFCS) reads to determine the crew's commanded targets.

### 4.1 MCP / FCU Selected Values (101–106)

These are BNR labels output by the FCU or MCP and consumed by the AFCS, FMS, and display systems. They represent the **currently selected guidance targets** as set by the flight crew.

| Label | Parameter | Sig Bits | Resolution | Full-Scale | Typical Range | Interval (ms) | Notes |
|-------|-----------|----------|------------|------------|---------------|--------------|-------|
| **101** | Selected Heading | 9 | 0.352° | ±180° | 0–360° | 31–63 | Heading bug position; signed two's complement; wraps at ±180° |
| **102** | Selected Altitude | 16 | 1 ft | ±65,536 ft | 0–50,000 ft | 100–200 | Bit 11 pad: VNAV Direct discrete. Sign bit 29 always 0 (altitude always positive in use) |
| **103** | Selected Airspeed / Mach | 11 | 0.25 kt | ±512 kt | 60–400 kt | 100–200 | When Mach mode selected, the same label may carry Mach × 100 in 0.01 Mach steps (implementation-specific); see label 106 |
| **104** | Selected Vertical Speed | 10 | 16 ft/min | ±16,384 ft/min | ±6,000 ft/min | 100–200 | Positive = climb. Sign at bit 29 |
| **106** | Selected Mach | 12 | 0.001 | ±4.096 | 0.10–0.92 | 31–63 | Separate label for Mach mode; when 103 carries Mach it may redundantly duplicate 106 |

**Word structure for label 101 — Selected Heading:**

```
 Bit: 32  31  30   29   28  27  26  25  24  23  22  21  20  12–11    10   9    8–1
      ┌───┬───┬───┬────┬───┬───┬───┬───┬───┬───┬───┬───┬───┬──────┬────┬────┬──────┐
      │ P │ 1 │ 1 │SGN │ 0 │ 0 │ 0 │ 0 │ 0 │ 0 │ D8│ D7│ D6│ ...  │ D1 │ D0 │LABEL │
      └───┴───┴───┴────┴───┴───┴───┴───┴───┴───┴───┴───┴───┴──────┴────┴────┴──────┘
             ↑SSM=11                 ↑Magnitude MSB (bit 19)         ↑Magnitude LSBs
                                       for 9-bit, data in bits 11–19
```

- 9 significant magnitude bits occupy bits 11–19
- Bits 20–28 are zero-padded (data_bits = 9, MSB at bit 19)
- Resolution = 180° / 2⁹ = 180° / 512 ≈ 0.352° per LSB
- Full-scale = ±512 × 0.352° = ±180°
- Heading 270° is encoded as −90° (two's complement, sign bit = 1)

> **Tip:** Because heading is modular (0°–360°), the signed encoding ±180° represents a full circle without discontinuity. A heading of 181° is encoded as −179°, and both decode correctly when wrapped.

**Word structure for label 102 — Selected Altitude:**

- 16 significant magnitude bits occupy bits 11–26
- Bits 27–28 are zero-padded
- Bit 11 is overloaded as a **VNAV Direct** discrete when the data value is non-zero. In practice, bit 11 carries the LSB of altitude (1 ft per LSB) and the VNAV Direct state is encoded by setting bit 11 to 1 while the remaining data is the commanded altitude.
- Resolution = 1 ft; full-scale = ±65,536 ft; typical range = 0–51,000 ft

---

### 4.2 Other Labels in the 100–177₈ Range

A selection of other standardised assignments in this band:

| Label | Parameter | Type | Typical Source | Notes |
|-------|-----------|------|---------------|-------|
| **101** | Selected Heading | BNR | FCU / MCP | See Section 4.1 |
| **102** | Selected Altitude | BNR | FCU / MCP | See Section 4.1 |
| **103** | Selected Airspeed | BNR | FCU / MCP | See Section 4.1 |
| **104** | Selected Vertical Speed | BNR | FCU / MCP | See Section 4.1; note: same label used for Selected VOR Freq (BCD) by some radio management computers |
| **105** | Selected Course / Localiser | BNR/BCD | FCU / Radio Mgmt | Selected front-course inbound heading to a VOR or ILS |
| **106** | Selected Mach | BNR | FCU / MCP | See Section 4.1 |
| **111** | Test Word A | BNR | FCU (test) | Internal calibration / built-in test; not used operationally |
| **137** | Flap Angle | BNR | Flap/Slat Computer | Commanded flap position; bit 11 pad carries Slats Extended discrete |

---

## 5. Labels 160–167₈: Radio Altimeter

Labels in the 160₈–167₈ range are associated with **radar/radio altimeter** systems. The radio altimeter measures the actual terrain clearance height (AGL) by transmitting an FM-CW radio signal downward and measuring the round-trip time. It operates only below approximately 2,500 ft AGL and is essential for autoland systems, GPWS/TAWS, and windshear alerting.

| Label | Parameter | Type | Sig Bits | Resolution | Typical Range | Interval (ms) | Notes |
|-------|-----------|------|----------|------------|---------------|--------------|-------|
| **164** | Radio Altitude (BNR) | BNR | 16 | 0.1245 ft | 0–2,500 ft | 25–50 | Bit 11 = Test Inhibit discrete; sign bit 29 negative → below ground reference |
| **165** | Radio Altitude (BCD) | BCD | 5 (D1 max 7) | 0.1 ft | 0–7,999.9 ft | 25–200 | Companion BCD label for legacy display systems |

**Label 164 detail:**

- **Encoding:** BNR, signed; 16 magnitude bits in bits 11–26
- **Resolution:** ≈ 0.1245 ft per LSB (= 8,192 ft / 2¹⁶)
- **Full-scale:** ±2¹⁶ × 0.1245 ft ≈ ±8,160 ft
- **Operational range:** 0 to approximately 2,500 ft AGL; negative values occur briefly when the aircraft bounces above the ground reference calibration point
- **Update rate:** 25–50 ms (every 25 ms minimum) — one of the fastest rates in the standard, required for autoland flare control
- **Bit 11 — Test Inhibit:** When set to 1, instructs the receiving system to suppress radio altitude-triggered warnings during self-test

**Label 165 — BCD companion:**

Some older display drivers and GPWS computers require BCD altitude. Label 165 provides the same measurement in 5-digit BCD format at 0.1 ft resolution. The update interval is wider (25–200 ms) than the BNR label because BCD consumers are generally less time-critical.

---

## 6. Labels 200–267₈: Air Data Computer (ADC)

The Air Data Computer (ADC) — also called the Air Data Reference (ADR) — derives aerodynamic data from the aircraft's pitot-static system and total-air-temperature probes. Its ARINC 429 outputs in the 200₈–267₈ range are among the most safety-critical words on the aircraft; they feed the AFCS, FMS, displays, and envelope protection systems.

> **SDI usage in ADC outputs:** Most ADC labels carry `SDI = 01` (installation 1) or `SDI = 02` (installation 2) on a dual-ADC aircraft, and `SDI = 03` (installation 3) on triple-ADC installations. Sinks that consume ADC data must filter by SDI to select the correct installation.

---

### 6.1 DME Data (201–202)

Although DME is a navigation radio function, its distance output is conventionally placed in the 200₈ range.

| Label | Parameter | Type | Sig Bits / Digits | Resolution | Range | Interval (ms) | Notes |
|-------|-----------|------|-------------------|------------|-------|--------------|-------|
| **201** | DME Distance (Display) | BCD | 5 (D1 max 7) | 0.01 NM | 0–799.99 NM | 83–167 | BCD display-format companion |
| **202** | DME Distance (BNR) | BNR | 17 | 0.00391 NM | 0–512 NM | 83–167 | Bits 11–12 carry mode/memory discretes |

**Label 202 detail:**

- 17 magnitude bits; resolution = 1/256 NM ≈ 0.00391 NM (≈ 23 ft)
- Full-scale = 2¹⁷ × 0.00391 = ±512 NM; operational DME range ≤ 390 NM
- **Bit 11** (LSB) — Memory bit: 1 = DME is using stored/memory channel (not actively tracking)
- **Bit 12** — Scan mode: 1 = frequency scanning active (ground station not yet acquired)

---

### 6.2 Barometric Altitude (203–204, 220, 251–252)

Barometric altitude is one of the most frequently transmitted parameters in the ARINC 429 ecosystem. Multiple labels carry the same parameter referred to different barometric pressure settings (useful on aircraft with separate crew and standby altimetry systems, or where RVSM requires independent cross-checks).

| Label | Parameter | Sig Bits | Resolution | Range | Interval (ms) | Notes |
|-------|-----------|----------|------------|-------|--------------|-------|
| **203** | Altitude — 1013.25 mb (QNE) | 17 | 1 ft | ±131,072 ft | 45–76 | Standard pressure reference; used for FL encoding in RVSM airspace |
| **204** | Altitude — Baro Setting 1 | 17 | 1 ft | ±131,072 ft | 45–76 | Corrected for crew baro set No. 1 |
| **220** | Altitude — Baro Setting 2 | 17 | 1 ft | ±131,072 ft | 45–75 | Corrected for crew baro set No. 2 |
| **251** | Altitude — Baro Setting 3 | 17 | 1 ft | ±131,072 ft | 45–75 | Third independent altimetry channel |
| **252** | Altitude — Baro Setting 4 | 17 | 1 ft | ±131,072 ft | 45–75 | Fourth independent altimetry channel (quad-ADC installations) |

**Common encoding for all altitude labels:**

```
 Bit:  29  28  27  26  ...  13  12  11
       ─── ─── ─── ───     ─── ─── ───
       SGN  0   D17  D16    D5  D4  D3  D2  D1  (LSB = 1 ft)
             ↑
          always 0 for 17-bit words
```

- 17 significant bits: bit 11 = 1 ft, bit 27 = 65,536 ft (2¹⁶ × 1 ft)
- Bit 28 = 0 (unused, zero-padded to fill the 18th magnitude bit position)
- Sign bit 29: 0 = above reference (positive altitude), 1 = below reference (negative altitude, rare below sea level)
- Full-scale: ±131,072 ft (±2¹⁷ × 1 ft)
- Typical operational range: −2,000 ft to +60,000 ft

**Why are there four separate altitude labels?**

RVSM (Reduced Vertical Separation Minimum) regulations require that an aircraft demonstrate independent altimetry cross-check capability. A triple-ADC aircraft may transmit:
- Label 203: Uncorrected standard pressure altitude (for ATC transponder)
- Label 204: Pilot's baro-corrected altitude (displayed on PFD #1)
- Label 220: Copilot's baro-corrected altitude (displayed on PFD #2)
- Label 251: Standby/third ADC output

Each ADC uses its own SDI code, so all four altitudes can coexist on the same bus if needed.

---

### 6.3 Airspeed and Mach (205–207, 210)

| Label | Parameter | Sig Bits | Resolution | Full-Scale | Typical Range | Interval (ms) | Notes |
|-------|-----------|----------|------------|------------|---------------|--------------|-------|
| **205** | Mach Number | 16 | 0.0625 | ±4,096 | 0.00–0.99 M | 76–175 | Positive, signed encoding; Mach never negative operationally |
| **206** | Calibrated Airspeed (CAS) | 14 | 0.0625 kt | ±1,024 kt | 50–450 kt | 76–175 | VMC and stall monitoring use this label |
| **207** | Maximum Operating Speed (V_MO) | 12 | 0.25 kt | ±1,024 kt | 250–380 kt | 76–175 | VMO/MMO speed limit broadcast by ADC to overspeed warning systems |
| **210** | True Airspeed (TAS) | 15 | 0.0625 kt | ±2,048 kt | 0–700 kt | 76–175 | Corrected for compressibility and altitude |

**Label 205 — Mach encoding notes:**

Mach number uses a 16-bit magnitude field (bits 11–26). Resolution = 0.0625 = 1/16 Mach. At cruise (Mach 0.82):

- Value = 0.82 / 0.0625 = 13.12 → rounds to 13 LSBs = 0.8125 (error < 0.01 Mach)
- In binary: `0000 0000 0000 1101`₂ in bits 26–11

---

### 6.4 Temperature (211, 213)

| Label | Parameter | Sig Bits | Resolution | Full-Scale | Typical Range | Interval (ms) | Notes |
|-------|-----------|----------|------------|------------|---------------|--------------|-------|
| **211** | Total Air Temperature (TAT) | 11 | 0.25 °C | ±512 °C | −75°C to +60°C | 250–750 | Also called RAT (Ram Air Temperature) |
| **213** | Static Air Temperature (SAT) | 11 | 0.25 °C | ±512 °C | −75°C to +35°C | 250–750 | Outside air temperature (OAT), corrected for adiabatic heating |

TAT is measured directly by the stagnation probe; SAT is computed from TAT with a recovery correction:

$$\text{SAT} = \frac{\text{TAT}}{1 + 0.2 \cdot M^2}$$

where M is the Mach number from label 205.

---

### 6.5 Altitude Rate (212)

| Label | Parameter | Sig Bits | Resolution | Full-Scale | Typical Range | Interval (ms) |
|-------|-----------|----------|------------|------------|---------------|--------------|
| **212** | Altitude Rate (Baro V/S) | 11 | 16 ft/min | ±32,768 ft/min | ±6,000 ft/min | 45–75 |

This is the **barometric rate of climb/descent** derived from the rate of change of static pressure. It is distinct from the inertial vertical speed (label 365) computed by the IRS. Positive = climb. The high update rate (45–75 ms) is required by AFCS vertical speed hold modes.

---

### 6.6 Angle of Attack (221–223, 241)

| Label | Parameter | Sig Bits | Resolution | Full-Scale | Interval (ms) | Notes |
|-------|-----------|----------|------------|------------|--------------|-------|
| **221** | AoA — Indicated | 12 | 0.0439° | ±180° | 45–75 | Uncorrected vane angle; used for alpha-floor protection |
| **222** | AoA — Probe 1 | 12 | 0.0439° | ±180° | 45–75 | Raw output of AoA sensor No. 1 |
| **223** | AoA — Probe 2 | 12 | 0.0439° | ±180° | 50–100 | Raw output of AoA sensor No. 2 |
| **241** | AoA — Corrected | 12 | 0.0439° | ±180° | 45–75 | Software-corrected for upwash, position error, and airspeed effects |

Resolution = 180° / 2¹² = 0.04394° ≈ 0.044°. With this resolution, a 1-degree AoA change occupies about 23 LSBs — sufficient for stall protection computing.

---

### 6.7 Pressure Parameters (215, 242, 246)

| Label | Parameter | Sig Bits | Resolution | Full-Scale | Interval (ms) | Notes |
|-------|-----------|----------|------------|------------|--------------|-------|
| **215** | Impact Pressure (Qc) | 9 | 1 (implementation-specific unit) | ±512 | 76–175 | Differential pressure (Pitot minus Static) used internally for CAS derivation |
| **242** | Total Pressure (Pt) | 16 | 0.03125 mb | 0–2,048 mb | 76–175 | Absolute stagnation pressure from pitot probe |
| **246** | Static Pressure, Corrected | 16 | 0.03125 mb | 0–2,048 mb | 76–175 | Position-error-corrected static pressure |

**Unit note for label 242 and 246:** 1 mb = 1 hPa. Standard sea-level pressure is 1013.25 mb. Typical cruise altitude (FL350) static pressure ≈ 238 mb. Resolution of 0.03125 mb is adequate for altitude computation.

---

### 6.8 BCD Companion Labels (230–236)

Several ADC parameters are transmitted in both BNR and BCD form. The BCD labels provide data for legacy display drivers and systems that lack BNR decoding capability.

| Label | Parameter (BCD) | BNR Equivalent | Digits | Resolution | Range | Interval (ms) |
|-------|-----------------|----------------|--------|------------|-------|--------------|
| **230** | True Airspeed (BCD) | 210 | 3 (D1 max 7) | 1 kt | 0–799 kt | 250–750 |
| **231** | Total Air Temperature (BCD) | 211 | 3 (D1 max 7) | 1 °C | 0–±799 °C | 250–750 |
| **233** | Static Air Temperature (BCD) | 213 | 3 (D1 max 7) | 1 °C | 0–±799 °C | 250–750 |
| **234** | Baro Correction — Source 1 | — | 5 (D1 max 7) | 1 mb | 0–79,999 mb | 76–175 |
| **236** | Baro Correction — Source 2 | — | 5 (D1 max 7) | 1 mb | 0–79,999 mb | 76–175 |

> **Label 034 vs. 234/236 for baro correction:** The standard defines barometric correction in both the 000–077₈ range (label 034₈) and the 200–267₈ range (labels 234₈ and 236₈). Label 034₈ from the ADC represents a general baro setting; labels 234₈ and 236₈ are source-specific values for cross-checking independent barometric channels. Consult the equipment ICD to determine which labels a specific ADC model transmits.

---

## 7. Labels 270–276₈: General-Purpose Discrete Words

### 7.1 Structure and Conventions

Labels **270₈ through 276₈** are reserved for **general-purpose discrete words** — ARINC 429 words where every bit in the data field (bits 11–29) carries an independent boolean signal. Each equipment type defines its own bit assignments within this range, so the bit map is equipment-specific. However, the structural conventions are standardised:

- Discretes fill from bit 11 upward (LSB end first)
- Bits that are not assigned should be transmitted as **0**
- The SSM field (bits 30–31) reports the overall health of the word:

| SSM (bits 31–30) | Meaning |
|------------------|---------|
| **00** | Verified Data, Normal Operation |
| **01** | No Computed Data |
| **10** | Functional Test |
| **11** | Failure Warning |

- When SSM ≠ `00`, sinks must not rely on any individual bit value
- Multiple LRU types (IRS, ADC, AFCS…) all transmit on label 270₈ — they are distinguished by SDI and/or by being on different physical buses

---

### 7.2 IRS Discrete Word 1 (Label 270) — Bit Assignment

This table shows the bit assignments used by a Honeywell-family IRS for its Discrete Word 1 transmitted at label 270₈. The word reports alignment status, fault conditions, and operating mode.

| Bit | Signal Name | Active State | Description |
|-----|-------------|-------------|-------------|
| 29 | IRS CYCLE | 1 | IRS is performing an internal computation cycle |
| 28 | Time to Align 3 | 1 | Alignment time remaining ≥ level 3 (longest) |
| 27 | Time to Align 2 | 1 | Alignment time remaining ≥ level 2 |
| 26 | Time to Align 1 | 1 | Alignment time remaining ≥ level 1 (shortest) |
| 25 | Enter Position | 1 | IRS requesting entry of initial position |
| 24 | ADC / IRU Fault | 1 = FAULT | Combined ADC and IRU fault condition |
| 23 | Excess Motion | 1 = ERROR | Excessive motion detected during alignment |
| 22 | No IRS Initialisation | 1 | Initial position has not been entered |
| 21 | Align Fault | 1 = FAULT | Fault detected during ground alignment |
| 20 | DC Fail on DC | 1 = FAIL | DC power failure while operating on DC |
| 19 | IRU Fault | 1 = FAULT | Inertial Reference Unit internal failure |
| 18 | ADC Fault | 1 = FAULT | Air Data Computer fault (IRS/ADC integrated unit) |
| 17 | IRS On DC | 1 | IRS is operating on DC power (battery) |
| 16 | IRS DC Fail | 1 = FAIL | IRS DC bus failure |
| 15 | Attitude Invalid | 1 = INVALID | Attitude outputs are not valid |
| 14 | Set Heading | 1 | Heading input required or being set |
| 13 | NAV Mode | 1 | IRS is in full Navigation mode (alignment complete) |
| 12 | Reverse Attitude Mode | 1 | Operating in degraded reverse attitude mode |
| 11 | Align Mode / Not Ready | 1 | IRS is in alignment mode and not ready for navigation |
| 9–10 | (SDI) | — | Source/Destination Identifier — installation number |
| 30–31 | SSM | `00` = Normal | Overall word validity |
| 32 | Parity | — | Odd parity |

**Alignment status decoding:**

The three "Time to Align" bits (26, 27, 28) form a 3-bit countdown:

| Bit 28 | Bit 27 | Bit 26 | Interpretation |
|--------|--------|--------|---------------|
| 0 | 0 | 0 | Alignment complete (or in NAV mode) |
| 0 | 0 | 1 | < 1 minute remaining |
| 0 | 1 | 0 | 1–3 minutes remaining |
| 0 | 1 | 1 | 3–5 minutes remaining |
| 1 | 0 | 0 | 5–7 minutes remaining |
| 1 | 0 | 1 | 7–9 minutes remaining |
| 1 | 1 | 0 | > 9 minutes remaining |
| 1 | 1 | 1 | Extended alignment |

**Typical alignment sequence:** On power-up, the IRS asserts bit 11 (Align Mode), bit 22 (No Initialisation), and bit 25 (Enter Position). Once the crew enters initial position, bit 22 and bit 25 clear. The "Time to Align" bits count down over the 10-minute ADIRU alignment period. When alignment completes, bit 13 (NAV Mode) asserts and bit 11 clears.

---

### 7.3 ADC Discrete Word 1 (Label 270) — Bit Assignment

A Collins-family ADC uses label 270₈ for its Discrete Word 1, reporting probe heating status, faults, and programming.

| Bit | Signal Name | Active State | Description |
|-----|-------------|-------------|-------------|
| 29 | Zero Ssec (Mach) | 1 = NO MACH | Mach correction removed from CAS |
| 28 | Baro Port A | 1 = BARO A | Barometric setting source A is active |
| 27 | AoA Correction Program | 1 = ALTERNATE | Non-standard AoA correction applied |
| 26 | Ssec Program | 1 = ALTERNATE | Non-standard static source error correction applied |
| 25 | VMO/MMO Alternate 4 | 1 = ALTERNATE | VMO/MMO limit table 4 active |
| 24 | VMO/MMO Alternate 3 | 1 = ALTERNATE | VMO/MMO limit table 3 active |
| 23 | VMO/MMO Alternate 2 | 1 = ALTERNATE | VMO/MMO limit table 2 active |
| 22 | VMO/MMO Alternate 1 | 1 = ALTERNATE | VMO/MMO limit table 1 active |
| 21 | AoA Unique | 1 = UNIQUE | Unique (non-standard) AoA calibration active |
| 20 | Onside AoA Fail | 1 = FAIL | AoA probe on this ADC's side has failed |
| 19 | Overspeed Warning | 1 = WARNING | VNE or VMO/MMO exceeded |
| 18 | Secondary AoA Heat | 1 = ON | Secondary AoA probe heater is energised |
| 17 | Primary AoA Heat | 1 = ON | Primary AoA probe heater is energised |
| 16 | TAT Heat | 1 = ON | Total Air Temperature probe heater is energised |
| 15 | Right Pitot/Static Heat | 1 = ON | Right pitot-static tube heater is energised |
| 14 | Left Pitot/Static Heat | 1 = ON | Left pitot-static tube heater is energised |
| 13 | ADC Fail | 1 = FAIL | ADC internal failure |
| 12 | Icing Detector 2 Heat | 1 = ON | Icing detector No. 2 heater is energised |
| 11 | Icing Detector 1 Heat | 1 = ON | Icing detector No. 1 heater is energised |

---

## 8. Labels 300–367₈: IRS / AHRS / Navigation BNR

The 300₈–367₈ band contains the most precision-critical outputs of the Inertial Reference System and AHRS. All parameters use BNR encoding. This band provides the real-time navigation state vector used by the FMS, AFCS, GPWS, TCAS, and display systems.

> **SDI in the IRS range:** A triple-IRS installation typically assigns SDI `01` to IRS Left, `10` to IRS Center, and `11` to IRS Right. Sinks serving a single installation (e.g., left FMC uses left IRS data) filter by SDI. Cross-side data is used for sanity checking.

> **Positive sense conventions:** Unless stated otherwise, all angular quantities use the ARINC 429 BNR sign convention: positive = North, East, Right, To, Above, Clockwise.

---

### 8.1 Position (310, 311)

| Label | Parameter | Sig Bits | Resolution | Range | Interval (ms) | Notes |
|-------|-----------|----------|------------|-------|--------------|-------|
| **310** | Latitude | 20 | 1.72 × 10⁻⁴ ° | ±90° | 100–200 | SDI bits used as data (20-bit magnitude); positive = North |
| **311** | Longitude | 20 | 1.72 × 10⁻⁴ ° | ±180° | 100–200 | SDI bits used as data (20-bit magnitude); positive = East |

**Resolution note:** 20 magnitude bits with resolution = 180° / 2²⁰ ≈ 1.72 × 10⁻⁴ ° ≈ **19 metres** at the equator. This is the highest positional resolution available on the standard ARINC 429 bus without use of the Part 3 file transfer protocol.

**SDI-as-data:** Both labels use bits 9–10 as the two LSBs of the magnitude, giving 20 bits (SDI 2 bits + bits 11–28 = 18 bits = 20 total). The SDI address is thus not available for installation identification on these words; system architecture must route the correct IRS bus to each sink by physical wiring rather than SDI filtering.

---

### 8.2 Ground Velocity, Track, and Heading (312–317, 320)

| Label | Parameter | Sig Bits | Resolution | Full-Scale | Typical Range | Interval (ms) | Notes |
|-------|-----------|----------|------------|------------|---------------|--------------|-------|
| **312** | Ground Speed | 15 | 0.125 kt | ±4,096 kt | 0–600 kt | 50–100 | Negative GS = moving backwards (rare; used in some test scenarios) |
| **313** | True Track Angle | 11 | 0.0879° | ±180° | ±180° | 25–50 | CW positive; 0° = North |
| **314** | True Heading | 15 | 0.00549° | ±180° | ±180° | 25–50 | CW positive; 0° = North; highest heading resolution label |
| **315** | Wind Speed | 8 | 3.12 kt | ±800 kt | 0–250 kt | 50–100 | Lower resolution than BCD companion (label 015) |
| **316** | Wind Direction (True) | 8 | 0.703° | ±180° | ±180° | 50–100 | From direction; positive = East of North |
| **317** | Magnetic Track Angle | 15 | 0.00549° | ±180° | ±180° | 25–50 | Magnetic heading corrected for drift angle |
| **320** | Magnetic Heading | 15 | 0.00549° | ±180° | ±180° | 25–50 | True heading corrected for magnetic variation |

**Heading resolution comparison:**

| Label | Parameter | Resolution |
|-------|-----------|------------|
| 014 | Magnetic Heading (BCD) | 1° |
| 313 | True Track (BNR) | 0.088° |
| 314 | True Heading (BNR) | 0.00549° |
| 317 | Magnetic Track (BNR) | 0.00549° |
| 320 | Magnetic Heading (BNR) | 0.00549° |

---

### 8.3 Flight Path and Drift (321–323)

| Label | Parameter | Sig Bits | Resolution | Full-Scale | Interval (ms) | Notes |
|-------|-----------|----------|------------|------------|--------------|-------|
| **321** | Drift Angle | 12 | 0.022° | ±90° | 25–50 | Angle between true heading and true track; positive = right drift |
| **322** | Flight Path Angle | 12 | 0.022° | ±90° | 25–50 | Angle of velocity vector above the horizontal; positive = climb |
| **323** | Flight Path Acceleration | 12 | 9.77 × 10⁻⁴ g | ±4 g | 10–20 | Rate of change of flight path angle velocity; 1 g = 9.81 m/s² |

**Relation between labels 313, 314, 321, and 322:**

```
True Heading (314)
      │
      ├── Drift Angle (321) ──→  True Track Angle (313)
      │
      └── (vertical component) ──→  Flight Path Angle (322)
```

- True Track = True Heading + Drift Angle (algebraically)
- Flight Path Angle is the vertical component of the velocity vector, not the pitch attitude

---

### 8.4 Attitude (324, 325)

| Label | Parameter | Sig Bits | Resolution | Full-Scale | Interval (ms) | Notes |
|-------|-----------|----------|------------|------------|--------------|-------|
| **324** | Pitch Attitude | 14 | 0.011° | ±180° | 10–20 | Positive = nose up; actual range ±90° |
| **325** | Roll Attitude | 14 | 0.011° | ±180° | 10–20 | Positive = right wing down; actual range ±180° |

Resolution for both = 180° / 2¹⁴ ≈ 0.0110°. At 10–20 ms update rate, attitude data is refreshed at 50–100 Hz, fast enough for all display and autoland applications.

**Pitch encoding note:** Pitch angle physically cannot exceed ±90°. The encoding uses a ±180° full-scale range (14 bits) to avoid numerical overflow at extreme nose-high or nose-low attitudes. Values beyond ±90° would be aerodynamically unusual but are encodable.

---

### 8.5 Angular Rates (326–330, 335–337)

Body-axis angular rates are measured by the IRS gyroscopes directly, without processing into Earth-referenced coordinates. They feed autopilot inner loops, stability augmentation systems, and rate-of-turn indicators.

| Label | Parameter | Sig Bits | Resolution | Full-Scale | Interval (ms) | Notes |
|-------|-----------|----------|------------|------------|--------------|-------|
| **326** | Body Pitch Rate | 13 | 0.015625 °/s | ±128 °/s | 10–20 | Positive = nose up |
| **327** | Body Roll Rate | 13 | 0.015625 °/s | ±128 °/s | 10–20 | Positive = right wing down |
| **330** | Body Yaw Rate | 13 | 0.015625 °/s | ±128 °/s | 10–20 | Positive = nose right |
| **334** | Platform Heading | 11 | 0.0879° | ±180° | 20–40 | Gyro platform heading (wander-azimuth systems); not available on strapdown IRS |
| **335** | Track Angle Rate | 11 | 0.015625 °/s | ±32 °/s | 10–20 | Rate of change of true track angle; equivalent to turn rate over ground (corrected) |
| **336** | Pitch Attitude Rate | 13 | 0.015625 °/s | ±128 °/s | 10–20 | Earth-referenced rate of change of pitch attitude |
| **337** | Roll Attitude Rate | 13 | 0.015625 °/s | ±128 °/s | 10–20 | Earth-referenced rate of change of roll attitude |

> **Errata note (Part 1-17 Errata 1):** Label 335 (Track Angle Rate) was corrected in the Errata to: positive sense = clockwise (CW), range = ±32 °/s, significant bits = 11, resolution = 0.015 °/s, update interval = 10 ms min / 20 ms max. Equipment predating the errata may have implemented the label with an inconsistent sign convention — verify against the equipment ICD.

**Body rate vs. attitude rate:**

| Label | Type | Frame | Typical Consumer |
|-------|------|-------|-----------------|
| 326–330 | Body rate | Body-fixed axes | Autopilot inner loop, SAS |
| 335–337 | Attitude rate | Earth-referenced | Display rate indication, FBW envelope |

---

### 8.6 Body-Axis Accelerations (331–333)

| Label | Parameter | Sig Bits | Resolution | Full-Scale | Interval (ms) | Notes |
|-------|-----------|----------|------------|------------|--------------|-------|
| **331** | Body Longitudinal Acceleration | 12 | 9.77 × 10⁻⁴ g | ±4 g | 10–20 | Positive = forward (thrust direction) |
| **332** | Body Lateral Acceleration | 12 | 9.77 × 10⁻⁴ g | ±4 g | 10–20 | Positive = right (starboard) |
| **333** | Body Normal Acceleration | 12 | 9.77 × 10⁻⁴ g | ±4 g | 10–20 | Positive = up (lift direction); 1 g = straight-and-level |

Resolution = 4 g / 2¹² = 1/1024 g ≈ 9.77 × 10⁻⁴ g ≈ 0.0096 m/s². At 10–20 ms update, these labels support g-load monitoring, structural load recording (QAR/DFDR), and flight envelope protection.

**Gravity note:** In straight-and-level unaccelerated flight, label 333 (normal acceleration) reads approximately +1.0 g. During a 2 g pull-up manoeuvre, it reads +2.0 g. In freefall (zero-g), it reads 0.0 g.

---

### 8.7 Inertial Vertical Data (360, 361, 365)

| Label | Parameter | Sig Bits | Resolution | Full-Scale | Typical Range | Interval (ms) | Notes |
|-------|-----------|----------|------------|------------|---------------|--------------|-------|
| **360** | Potential Vertical Speed | 13 | 4 ft/min | ±32,768 ft/min | ±6,000 ft/min | 10–20 | Predicted V/S based on current energy state |
| **361** | Inertial Altitude | 20 | 0.125 ft | ±131,072 ft | ±60,000 ft | 20–40 | SDI used as data; pure inertial altitude (unbaro-corrected) |
| **365** | Inertial Vertical Speed (IVS) | 15 | 1 ft/min | ±32,768 ft/min | ±6,000 ft/min | 20–40 | Higher resolution than baro V/S (label 212); less susceptible to atmospheric noise |

**Inertial vs. barometric vertical speed:**

| Parameter | Label | Source | Pros | Cons |
|-----------|-------|--------|------|------|
| Baro V/S | 212 (ADC) | Static pressure rate | Absolute; correlated to altimeter | Noisy; lags in turbulence |
| Inertial V/S | 365 (IRS) | Accelerometer integration | Smooth; fast | Drifts with time |
| Potential V/S | 360 (IRS) | Energy state prediction | Predictive | Model-dependent |

---

### 8.8 Navigation-Axis Accelerations and Velocities (362–364, 366–367)

These labels provide the IRS navigation output in Earth-referenced (navigation) coordinates rather than body-fixed coordinates.

| Label | Parameter | Sig Bits | Resolution | Full-Scale | Interval (ms) | Notes |
|-------|-----------|----------|------------|------------|--------------|-------|
| **362** | Along-Track Acceleration | 12 | 9.77 × 10⁻⁴ g | ±4 g | 10–20 | Horizontal acceleration along the current ground track |
| **363** | Cross-Track Acceleration | 12 | 9.77 × 10⁻⁴ g | ±4 g | 10–20 | Horizontal acceleration perpendicular to ground track |
| **364** | Vertical Acceleration | 12 | 9.77 × 10⁻⁴ g | ±4 g | 10–20 | Vertical (up/down) acceleration; 1 g = hovering |
| **366** | North–South Velocity | 15 | 0.125 kt | ±4,096 kt | ±600 kt | 50–100 | Positive = northbound |
| **367** | East–West Velocity | 15 | 0.125 kt | ±4,096 kt | ±600 kt | 100–200 | Positive = eastbound |

**Vector relationship to ground speed and track:**

```
Ground Speed (312) = √[ N-S Velocity (366)² + E-W Velocity (367)² ]
True Track (313)   = atan2( E-W Velocity, N-S Velocity )
```

Labels 366 and 367 are therefore redundant with 312 + 313 in a well-functioning IRS, but are provided for maximum flexibility in consumer calculations.

---

## 9. Labels 350–357₈: Maintenance Data

Labels **350₈ through 357₈** are reserved for **general-purpose maintenance (BITE) data**. Their structure mirrors that of the discrete word range (270₈–276₈) but their content is not used during normal flight operations. Typical uses:

- Built-In Test Equipment (BITE) fault summaries
- Failure code transmission to the Central Maintenance Computer (CMC)
- Configuration and programming identification

**Conventions:**

- Use labels 350₈ through 357₈ in ascending sequence when multiple maintenance words are needed
- Bit assignments are equipment-specific; consult the equipment's ARINC 700-series equipment characteristic and ICD
- Maintenance words may contain Discrete, BCD, or BNR data but **must not** carry ISO Alphabet No. 5 (text) content
- SSM encoding follows the same rules as the underlying data type (Discrete, BNR, or BCD)
- Maintenance words are typically transmitted at low rate (250 ms – 2 s intervals) and are filtered by most operational sinks

---

## 10. Labels 370–377₈: Special Labels

### 10.1 Equipment Identifier Word (377)

Label **377₈** is the **Equipment Identifier Word** — a standardised mechanism by which any LRU can broadcast its own identity. When received, it allows a sink (or a data concentrator) to determine exactly which type of black box is on the sending bus, without relying on physical wiring documentation.

**Word structure (label 377₈):**

```
 Bit:  32  31  30  29–18        17–14        13–10         9   8–1
       ┌───┬───┬───┬────────────┬────────────┬────────────┬───┬──────┐
       │ P │SM │SM │ EQ ID HEX  │  EQ ID HEX │  LABEL HEX │SDI│ 377  │
       └───┴───┴───┴────────────┴────────────┴────────────┴───┴──────┘
                    ↑                                       ↑
              High 12 bits of                         Installation
              equipment hex code                        number
```

The Equipment ID is a 3-digit hexadecimal code (12 bits, bits 18–29) followed by the 3-digit octal label code (12 bits, bits 10–17) of the most recently transmitted word. This is not a real-time echo; rather, it is a static word broadcast once and provides the receiving system with the source's equipment type.

**Example:** A Collins AHZ-600 AHRS transmits `377` with Equipment ID `0A1` and label `314` (True Heading). A receiving FMC can then confirm it is receiving True Heading data from a Collins AHZ-600, not a Honeywell LASEREF or a different equipment.

**Transmission notes:**

- Label 377 is typically transmitted at a **low rate** (once every 1–5 seconds) — it is informational, not flight-critical
- The SDI in the 377 word identifies the transmitting installation
- Not all equipment implements label 377; legacy LRUs pre-dating the standardisation of this word will not transmit it

---

## 11. Master Label Index

The following table lists all labels documented in this reference, sorted by octal code. For full details refer to the section indicated.

| Label (Oct) | Label (Dec) | Parameter | Type | Source LRU | Section |
|-------------|-------------|-----------|------|------------|---------|
| **010** | 8 | Latitude (BCD) | BCD | IRS | §3.1 |
| **011** | 9 | Longitude (BCD) | BCD | IRS | §3.1 |
| **012** | 10 | Ground Speed (BCD) | BCD | IRS | §3.1 |
| **013** | 11 | True Track Angle (BCD) | BCD | IRS | §3.1 |
| **014** | 12 | Magnetic Heading (BCD) | BCD | IRS | §3.1 |
| **015** | 13 | Wind Speed (BCD) | BCD | IRS | §3.1 |
| **016** | 14 | Wind Direction (BCD) | BCD | IRS | §3.1 |
| **024** | 20 | Selected Course (VOR/ILS) | BCD | VOR Rcvr | §3.2 |
| **034** | 28 | VOR/ILS Tuned Frequency | BCD | VOR Rcvr | §3.2 |
| **034** | 28 | Baro Correction (mb) | BCD | ADC | §3.2, §6.8 |
| **035** | 29 | DME Tuned Frequency | BCD | DME Rcvr | §3.2 |
| **044** | 36 | True Heading (BCD) | BCD | IRS | §3.1 |
| **101** | 65 | Selected Heading | BNR | FCU/MCP | §4.1 |
| **102** | 66 | Selected Altitude | BNR | FCU/MCP | §4.1 |
| **103** | 67 | Selected Airspeed | BNR | FCU/MCP | §4.1 |
| **104** | 68 | Selected Vertical Speed | BNR | FCU/MCP | §4.1 |
| **106** | 70 | Selected Mach | BNR | FCU/MCP | §4.1 |
| **137** | 95 | Flap Angle | BNR | Flap Computer | §4.2 |
| **164** | 116 | Radio Altitude (BNR) | BNR | Radio Altimeter | §5 |
| **165** | 117 | Radio Altitude (BCD) | BCD | Radio Altimeter | §5 |
| **201** | 129 | DME Distance (Display, BCD) | BCD | DME | §6.1 |
| **202** | 130 | DME Distance (BNR) | BNR | DME | §6.1 |
| **203** | 131 | Altitude — 1013.25 mb | BNR | ADC | §6.2 |
| **204** | 132 | Altitude — Baro Set 1 | BNR | ADC | §6.2 |
| **205** | 133 | Mach Number | BNR | ADC | §6.3 |
| **206** | 134 | Calibrated Airspeed (CAS) | BNR | ADC | §6.3 |
| **207** | 135 | Maximum Operating Speed (VMO) | BNR | ADC | §6.3 |
| **210** | 136 | True Airspeed (TAS) | BNR | ADC | §6.3 |
| **211** | 137 | Total Air Temperature (TAT) | BNR | ADC | §6.4 |
| **212** | 138 | Altitude Rate (Baro V/S) | BNR | ADC | §6.5 |
| **213** | 139 | Static Air Temperature (SAT) | BNR | ADC | §6.4 |
| **215** | 141 | Impact Pressure (Qc) | BNR | ADC | §6.7 |
| **220** | 144 | Altitude — Baro Set 2 | BNR | ADC | §6.2 |
| **221** | 145 | AoA — Indicated | BNR | ADC | §6.6 |
| **222** | 146 | AoA — Probe 1 | BNR | ADC | §6.6 |
| **223** | 147 | AoA — Probe 2 | BNR | ADC | §6.6 |
| **230** | 152 | True Airspeed (BCD) | BCD | ADC | §6.8 |
| **231** | 153 | Total Air Temperature (BCD) | BCD | ADC | §6.8 |
| **233** | 155 | Static Air Temperature (BCD) | BCD | ADC | §6.8 |
| **234** | 156 | Baro Correction — Source 1 (BCD) | BCD | ADC | §6.8 |
| **236** | 158 | Baro Correction — Source 2 (BCD) | BCD | ADC | §6.8 |
| **241** | 161 | AoA — Corrected | BNR | ADC | §6.6 |
| **242** | 162 | Total Pressure | BNR | ADC | §6.7 |
| **246** | 166 | Static Pressure, Corrected | BNR | ADC | §6.7 |
| **251** | 169 | Altitude — Baro Set 3 | BNR | ADC | §6.2 |
| **252** | 170 | Altitude — Baro Set 4 | BNR | ADC | §6.2 |
| **270** | 184 | Discrete Word 1 (IRS) | DISC | IRS | §7.2 |
| **270** | 184 | Discrete Word 1 (ADC) | DISC | ADC | §7.3 |
| **310** | 200 | Latitude (BNR) | BNR | IRS | §8.1 |
| **311** | 201 | Longitude (BNR) | BNR | IRS | §8.1 |
| **312** | 202 | Ground Speed | BNR | IRS | §8.2 |
| **313** | 203 | True Track Angle | BNR | IRS | §8.2 |
| **314** | 204 | True Heading | BNR | IRS | §8.2 |
| **315** | 205 | Wind Speed | BNR | IRS | §8.2 |
| **316** | 206 | Wind Direction (True) | BNR | IRS | §8.2 |
| **317** | 207 | Magnetic Track Angle | BNR | IRS | §8.2 |
| **320** | 208 | Magnetic Heading | BNR | IRS | §8.2 |
| **321** | 209 | Drift Angle | BNR | IRS | §8.3 |
| **322** | 210 | Flight Path Angle | BNR | IRS | §8.3 |
| **323** | 211 | Flight Path Acceleration | BNR | IRS | §8.3 |
| **324** | 212 | Pitch Attitude | BNR | IRS/AHRS | §8.4 |
| **325** | 213 | Roll Attitude | BNR | IRS/AHRS | §8.4 |
| **326** | 214 | Body Pitch Rate | BNR | IRS | §8.5 |
| **327** | 215 | Body Roll Rate | BNR | IRS | §8.5 |
| **330** | 216 | Body Yaw Rate | BNR | IRS | §8.5 |
| **331** | 217 | Body Longitudinal Acceleration | BNR | IRS | §8.6 |
| **332** | 218 | Body Lateral Acceleration | BNR | IRS | §8.6 |
| **333** | 219 | Body Normal Acceleration | BNR | IRS | §8.6 |
| **334** | 220 | Platform Heading | BNR | IRS | §8.5 |
| **335** | 221 | Track Angle Rate | BNR | IRS | §8.5 |
| **336** | 222 | Pitch Attitude Rate | BNR | IRS | §8.5 |
| **337** | 223 | Roll Attitude Rate | BNR | IRS | §8.5 |
| **350–357** | 232–239 | Maintenance Data (BITE) | MAINT | Any LRU | §9 |
| **360** | 240 | Potential Vertical Speed | BNR | IRS | §8.7 |
| **361** | 241 | Inertial Altitude | BNR | IRS | §8.7 |
| **362** | 242 | Along-Track Acceleration | BNR | IRS | §8.8 |
| **363** | 243 | Cross-Track Acceleration | BNR | IRS | §8.8 |
| **364** | 244 | Vertical Acceleration | BNR | IRS | §8.8 |
| **365** | 245 | Inertial Vertical Speed | BNR | IRS | §8.7 |
| **366** | 246 | North–South Velocity | BNR | IRS | §8.8 |
| **367** | 247 | East–West Velocity | BNR | IRS | §8.8 |
| **377** | 255 | Equipment Identifier Word | Special | Any LRU | §10.1 |

---

## See Also

- [What is ARINC 429?](arinc-intro) — Full introduction to the ARINC 429 standard, including bus topology, word structure, and data types
- [Equipment File Format](arinc-equipment-file-format) — How to configure label decoding in Aviologic equipment files
- [Logic API Reference](arinc-logic-api) — Python API for reading and writing ARINC 429 labels in logic files
