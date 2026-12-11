# Equipment File Format

## Table of Contents

1. [Overview](#1-overview)
2. [The ARINC 429 Word](#2-the-arinc-429-word)
3. [File Structure Overview](#3-file-structure-overview)
4. [Top-Level Fields](#4-top-level-fields)
5. [Label Keys](#5-label-keys)
6. [Common Label Fields](#6-common-label-fields)
7. [Data Type: BNR](#7-data-type-bnr)
8. [Data Type: BCD](#8-data-type-bcd)
9. [Data Type: DISCRETE](#9-data-type-discrete)
10. [Sub-Schemas](#10-sub-schemas)
11. [Complete Example](#11-complete-example)
12. [Field Reference Summary](#12-field-reference-summary)

---

## 1. Overview

An **equipment file** is a JSON configuration file that describes a single avionics Line Replaceable Unit (LRU) and its ARINC 429 data bus. It acts as a machine-readable datasheet: you list every ARINC 429 label the unit produces (or receives), along with how each label is encoded, its transmission timing, and its valid data range.

When the software loads an equipment file via `ArincEquipFile`, it parses the JSON, validates every field, and instantiates a Python equipment object. Each configured label becomes a named attribute of that object. The equipment object is then used by the application to configure the ARINC 429 interface hardware cards.

```
 Equipment File (JSON)
        │
        ▼
  ArincEquipFile loader
        │  validates schema
        │  creates label objects
        ▼
  Equipment object  ──►  my_equip.roll
                    ──►  my_equip.pitch
                    ──►  my_equip.irs_disc.align_mode
        │
        ▼
  ARINC 429 Interface Card
```

### Typical Workflow

1. Obtain the ARINC 429 ICD (Interface Control Document) for the target avionics unit.
2. Create a new JSON file and fill in the top-level metadata (`brand`, `name`, `description`).
3. Add one entry to the `labels` dictionary for each ARINC 429 label you need.
4. Load the file — the software reports any validation errors with helpful messages.
5. Access label values in code via `my_equip.<label_key>.value`.

> For physical-layer details (voltage levels, bit rates, word structure) see [What is ARINC 429?](arinc-intro).

---

## 2. The ARINC 429 Word

Understanding the 32-bit word structure helps make sense of the configuration fields. Each ARINC 429 message is a single 32-bit word transmitted **LSB first** (bit 1 goes on the wire first).

```
 Bit:  32   31   30  | 29 ——————————————— 11 | 10   9  |  8 ——————— 1
      ┌────┬────┬────┬───────────────────────┬─────────┬────────────┐
      │PAR │SSM │SSM │  DATA  (up to 19 bits) │   SDI   │   LABEL    │
      └────┴────┴────┴───────────────────────┴─────────┴────────────┘
       ↑                                                 ↑
    Parity                                         Transmitted first
    (odd)
```

| Field  | Bits  | Width  | Description |
|--------|-------|--------|-------------|
| LABEL  | 1–8   | 8 bits | The label code — a 3-digit octal number (000₈–377₈). Transmitted LSB-first; bit-reversal is applied automatically by the hardware. |
| SDI    | 9–10  | 2 bits | Source/Destination Identifier. Distinguishes multiple sources transmitting the same label on the same bus. Can optionally be used as an extension of the data field (`sdi_is_data`). |
| DATA   | 11–29 | 19 bits | Payload. Encoding depends on the label type (BNR, BCD, or DISCRETE). |
| SSM    | 30–31 | 2 bits | Sign/Status Matrix. Encodes data validity, sign, or extra BCD digits depending on the label type and `ssm_function`. |
| PARITY | 32    | 1 bit  | Odd parity over bits 1–31. Computed and verified automatically by the hardware. |

---

## 3. File Structure Overview

An equipment file is a UTF-8 encoded JSON object with four top-level fields and a `labels` dictionary:

```json
{
    "brand": "Manufacturer Name",
    "name": "equipment_variable_name",
    "description": "Human-readable description of this equipment",
    "note": "Optional free-text note",
    "speed": "S100_KHZ",
    "labels": {
        "label_key_1": { ... },
        "label_key_2": { ... }
    }
}
```

The `labels` dictionary must contain at least one label. All other top-level fields except `note` and `speed` are required.

---

## 4. Top-Level Fields

### `brand` *(string, required)*

The manufacturer or brand name of the equipment.

```json
"brand": "Honeywell"
```

---

### `name` *(string, required)*

A unique identifier used as the Python variable name for this equipment when loaded in application code. Must contain only **letters** (`A–Z`, `a–z`), **digits** (`0–9`), and **underscores** (`_`). No spaces or special characters.

```json
"name": "c_irs"
```

> When loaded, labels are accessed as `c_irs.lat`, `c_irs.roll`, `c_irs.irs_disc`, etc.

---

### `description` *(string, required)*

A human-readable description of what this equipment is.

```json
"description": "Inertial Reference System"
```

---

### `note` *(string, optional)*

An informal free-text field for additional information (e.g. which unit it represents, a serial number, installation position). This field is not validated or processed by the software.

```json
"note": "CENTER"
```

---

### `speed` *(string, optional)*

The bus speed of the unit: `S12_KHZ` (12.5 kHz, low speed), `S50_KHZ` or `S100_KHZ` (100 kHz, high speed). A card's port can take its speed from the units on it (**Take the speed from the equipment**, see [ARINC 429 card](arinc-card#wire-units-to-a-port)), unless you set the port's speed. Leave it out when the unit can run at either speed: the port then keeps its own.

```json
"speed": "S100_KHZ"
```

---

### `labels` *(object, required)*

A dictionary where each key is a label identifier and each value is a label configuration object. Must contain at least one entry. See [Section 5](#5-label-keys) and onward for the full label specification.

---

## 5. Label Keys

Each key in the `labels` dictionary:

- **Becomes a Python attribute name** on the loaded equipment object. A label keyed as `"roll"` is accessed as `my_equip.roll` in code.
- **Must follow naming rules**: only letters (`A–Z`, `a–z`), digits (`0–9`), and underscores (`_`). No spaces or dashes.
- **Should be descriptive** — typically derived from the parameter name in the equipment ICD.

```json
"labels": {
    "roll":     { ... },
    "pitch":    { ... },
    "irs_disc": { ... }
}
```

---

## 6. Common Label Fields

The following fields apply to **all** label types (BNR, BCD, and DISCRETE).

---

### `label` *(string, required)*

The ARINC 429 label number in **octal notation**, provided as a string. Valid range: `"0"` to `"377"` (octal), corresponding to decimal 0–255.

```json
"label": "325"
```

> Label numbers are listed in the equipment's ARINC 429 ICD. They must be entered as octal strings exactly as they appear in the ICD — do not convert to decimal.

---

### `data_type` *(string, required)*

Selects the bit-encoding format for this label's data field. Must be one of:

| Value | Description |
|-------|-------------|
| `"BNR"` | **Binary Number Representation** — a fixed-point binary integer, signed or unsigned. Used for continuously varying quantities such as angles, speeds, and positions. |
| `"BCD"` | **Binary Coded Decimal** — each group of bits encodes one decimal digit. Used where decimal display fidelity is required (e.g. legacy heading and speed displays). |
| `"DISCRETE"` | A word where individual bits carry independent boolean meanings — flags, mode selections, and fault indicators. Individual bits are accessed by name via `pad_bits`. |

---

### `channel_direction` *(string, optional, obsolete)*

An equipment file has no direction: the card's port it is wired to gives it. On a **TX** port the card sends the file's labels; on an **RX** port it receives them. The same file can so be used both ways, for example to simulate an air data computer or to listen to a real one.

Older files carry `"channel_direction": "TX"` or `"RX"` on each label. They still load, and the Equipment Editor keeps the value as it is, but nothing uses it. New labels are written without it. When given, it must be `"TX"` or `"RX"`.

Since ARINC 429 is one-way, a file describes the labels of **one bus**. A unit that sends and receives uses one file per bus.

---

### `description` *(string, required)*

A short human-readable description of the physical or logical quantity this label represents.

```json
"description": "Roll Angle"
```

---

### `sdi` *(integer, required)*

The **Source/Destination Identifier** initial value (bits 9–10 of the ARINC word). Valid values: `0`, `1`, `2`, `3`.

When multiple LRUs transmit the same label on the same bus, the SDI field distinguishes them — for example, SDI `1` = Left IRS, SDI `2` = Right IRS, SDI `3` = Center IRS. Use `0` when SDI routing is not used for this label.

```json
"sdi": 0
```

---

### `sdi_is_data` *(boolean, required)*

When `true`, the two SDI bits (bits 9–10) are treated as an extension of the data field rather than as a source/destination identifier. This provides 2 extra data bits at the cost of losing SDI routing capability.

| Value | Behavior |
|-------|----------|
| `false` | SDI bits carry the routing identifier set by the `sdi` field. |
| `true`  | SDI bits are part of the data payload, increasing maximum data capacity by 2 bits. |

```json
"sdi_is_data": false
```

---

### `ssm` *(string, conditionally required)*

The **Sign/Status Matrix** initialization value. Encodes data validity and source status. Whether this field is required depends on the label type — see each type's section for details.

**For BNR and DISCRETE labels** — always required:

| Value | Meaning |
|-------|---------|
| `"NORMAL_OPERATION"` | Data is valid; the source is operating normally. |
| `"FAILURE_WARNING"`  | The source has detected an internal failure. Data should not be trusted. |
| `"NO_COMP_DATA"`     | Data has not been computed (e.g. IRS alignment in progress). |
| `"FUNCTION_TEST"`    | The source is in a self-test mode. |

**For BCD labels** — required only when `ssm_function` is `"SYSTEM_STATUS"` (see [Section 8](#8-data-type-bcd)).

```json
"ssm": "NORMAL_OPERATION"
```

---

### `data_init` *(string, required)*

The initial value loaded into the label's data field at software startup, before any value is set programmatically. Must be a string in one of the following formats:

| Format | Example | Notes |
|--------|---------|-------|
| Decimal integer | `"0"`, `"-90"`, `"1234"` | Signed or unsigned integer |
| Decimal float | `"0.0"`, `"-3.14"`, `"90.5"` | Floating-point (not valid for DISCRETE labels) |
| Scientific notation | `"1.5e2"` | Equivalent to `150.0` |
| Hexadecimal | `"0xFF"`, `"0x1A4"` | Prefix `0x`, upper or lowercase digits |
| Binary | `"0b1010"`, `"0b0001"` | Prefix `0b` |

```json
"data_init": "0"
```

> For most simulation use cases `"0"` is the correct starting value. For DISCRETE labels, only integer formats (decimal, hex, binary) are valid — a float string will cause a validation error.

---

### `timing_ms` *(object, required)*

Specifies the label's transmission timing in milliseconds. See [Section 10.1](#101-timing_ms) for the full sub-schema. Values should come from the equipment ICD.

```json
"timing_ms": {
    "min": 10.0,
    "max": 20.0
}
```

---

### `pad_bits` *(object, required)*

Defines named bit-level accessors for individual bits or bit ranges within the label word. Required for all label types — use an empty object `{}` if no pad bits are needed. This is the **primary data mechanism for DISCRETE labels**. See [Section 10.3](#103-pad_bits) for the full sub-schema.

```json
"pad_bits": {}
```

---

## 7. Data Type: BNR

BNR (Binary Number Representation) encodes a fixed-point value as a binary integer. The magnitude bits are **left-aligned** within the data field (MSB at bit 29, padding at the low end). When `data_is_signed` is `true`, the sign bit occupies the position immediately above the magnitude bits.

In addition to all [common fields](#6-common-label-fields), BNR labels require the following fields.

---

### `data_bits` *(integer, required for BNR)*

The number of **magnitude bits**. The sign bit (when `data_is_signed` is `true`) is counted separately and placed automatically above the magnitude bits. Do not include the sign bit in this count.

The maximum value depends on whether the SDI bits are used as data and whether the value is signed:

| `sdi_is_data` | `data_is_signed` | Max `data_bits` | Total bits used |
|:---:|:---:|:---:|---|
| `false` | `false` | **19** | 19 magnitude bits |
| `false` | `true`  | **18** | 18 magnitude + 1 sign = 19 |
| `true`  | `false` | **21** | 21 magnitude bits (SDI as 2 extra bits) |
| `true`  | `true`  | **20** | 20 magnitude + 1 sign = 21 |

```json
"data_bits": 14
```

---

### `data_is_signed` *(boolean, required for BNR)*

Whether the encoded value can be negative.

| Value | Behavior |
|-------|----------|
| `true`  | Two's complement — one bit above the magnitude is the sign bit. The value ranges from approximately `−(2^data_bits × resolution)` to `+(2^data_bits × resolution − 1)`. |
| `false` | Unsigned — no sign bit. The value ranges from `0` to `(2^data_bits − 1) × resolution`. |

```json
"data_is_signed": true
```

---

### `value_resolution` *(number, required for BNR)*

The LSB weight in engineering units. The floating-point value is computed as:

```
value = raw_integer × value_resolution
```

To determine the correct resolution from an ICD, use:

```
value_resolution = max_range / 2^(data_bits)
```

For example, for a ±180° heading with 15 magnitude bits:

```
value_resolution = 180.0 / 2^15 = 0.0054931640625 °/LSB
```

```json
"value_resolution": 0.010986328125
```

---

### `value_clamping` *(object, required for BNR)*

Engineering-unit limits applied when the label's `value` property is written. See [Section 10.2](#102-value_clamping).

```json
"value_clamping": {
    "enable": true,
    "min": -180.0,
    "max":  180.0
}
```

---

### Complete BNR Example

```json
"roll": {
    "label": "325",
    "data_type": "BNR",
    "description": "Roll Angle",
    "sdi": 0,
    "sdi_is_data": false,
    "data_bits": 14,
    "data_is_signed": true,
    "value_resolution": 0.010986328125,
    "ssm": "NORMAL_OPERATION",
    "data_init": "0",
    "timing_ms": {
        "min": 10.0,
        "max": 20.0
    },
    "value_clamping": {
        "enable": true,
        "min": -180.0,
        "max":  180.0
    },
    "pad_bits": {}
}
```

---

## 8. Data Type: BCD

BCD (Binary Coded Decimal) encodes a decimal number digit by digit. Each BCD digit occupies 1–4 bits. Digits are **left-aligned** within the data field (MSB of the most-significant digit at bit 29).

In addition to all [common fields](#6-common-label-fields), BCD labels require the following fields.

---

### `bcd_digits` *(number or string, required for BCD)*

Defines the number and bit-width of each BCD digit. Two equivalent formats are accepted.

#### Format 1 — Float shorthand *(recommended)*

A floating-point number where:
- The **integer part** = number of full 4-bit (nibble) digits.
- The **fractional part × 4** = the bit width of the leading partial digit.

| Float  | Equivalent string | Bit widths (MSB→LSB)     | Total bits |
|--------|-------------------|--------------------------|:---:|
| `1.0`  | `"4"`             | 4                        | 4  |
| `2.0`  | `"44"`            | 4, 4                     | 8  |
| `3.75` | `"3444"`          | 3, 4, 4, 4               | 15 |
| `4.5`  | `"24444"`         | 2, 4, 4, 4, 4            | 18 |
| `4.75` | `"34444"`         | 3, 4, 4, 4, 4            | 19 |
| `5.0`  | `"44444"`         | 4, 4, 4, 4, 4            | 20 |
| `5.25` | `"144444"`        | 1, 4, 4, 4, 4, 4         | 21 |
| `5.75` | `"344444"`        | 3, 4, 4, 4, 4, 4         | 23 |

#### Format 2 — Digit string *(for custom layouts)*

A string of 1–6 characters, each character (`"1"`–`"4"`) specifying the bit width of one digit, ordered MSB→LSB.

```
"3444"   →  4 digits: 3-bit, 4-bit, 4-bit, 4-bit  (15 bits total)
"24444"  →  5 digits: 2-bit, 4-bit, 4-bit, 4-bit, 4-bit  (18 bits total)
```

```json
"bcd_digits": 5.25
```

**Maximum allowed `bcd_digits` by configuration:**

| `ssm_function`        | `sdi_is_data` | Max `bcd_digits` (float) | Available bits |
|-----------------------|:---:|:---:|:---:|
| `"SYSTEM_STATUS"`     | `false` | **4.75** | 19 |
| `"SYSTEM_STATUS"`     | `true`  | **5.25** | 21 |
| `"DIGIT_EXTENSION"`   | `false` | **5.25** | 21 |
| `"DIGIT_EXTENSION"`   | `true`  | **5.75** | 23 |

---

### `ssm_function` *(string, required for BCD)*

Determines what the two SSM bits (bits 30–31) encode for this BCD label:

| Value | Description |
|-------|-------------|
| `"SYSTEM_STATUS"` | SSM bits carry standard data validity status. The `ssm` field **must** be specified. This is the most common choice. |
| `"DIGIT_EXTENSION"` | SSM bits are repurposed as 2 extra BCD data bits, extending digit capacity by a fractional digit. The `ssm` field must **not** be present. |
| `"DATA_SIGN"` | SSM bits encode the arithmetic sign of the BCD value (positive/negative, or directional equivalents such as NORTH/SOUTH). The `ssm` field must **not** be present. |

```json
"ssm_function": "SYSTEM_STATUS"
```

> When using `"DATA_SIGN"`, the sign is read and written automatically through the label's `value` property using the sign conventions: `PLUS` / `NORTH` / `EAST` / `RIGHT` / `TO` / `ABOVE` = positive; `MINUS` / `SOUTH` / `WEST` / `LEFT` / `FROM` / `BELOW` = negative.

---

### `value_resolution` *(number, required for BCD)*

Scale factor applied to the decoded BCD integer to obtain the engineering-unit value.

```
value = decoded_bcd_integer × value_resolution
```

For most BCD labels this is `1.0` (the decoded BCD integer is already in engineering units).

```json
"value_resolution": 1.0
```

---

### `value_clamping` *(object, required for BCD)*

Engineering-unit limits. See [Section 10.2](#102-value_clamping).

```json
"value_clamping": {
    "enable": true,
    "min": 0.0,
    "max": 3599.0
}
```

---

### Complete BCD Example

```json
"lat_bcd": {
    "label": "10",
    "data_type": "BCD",
    "description": "Latitude",
    "sdi": 0,
    "sdi_is_data": true,
    "bcd_digits": 5.25,
    "ssm_function": "SYSTEM_STATUS",
    "ssm": "NORMAL_OPERATION",
    "value_resolution": 1.0,
    "data_init": "0",
    "timing_ms": {
        "min": 250.0,
        "max": 500.0
    },
    "value_clamping": {
        "enable": true,
        "min": -90.0,
        "max":  90.0
    },
    "pad_bits": {}
}
```

---

## 9. Data Type: DISCRETE

A DISCRETE label word carries multiple independent boolean or multi-bit status flags packed into a single 32-bit word. There are no numeric data fields — individual bits are named and accessed through the `pad_bits` dictionary, which is the **primary data mechanism** for this label type.

DISCRETE data is **right-aligned** within bits 11–29 (19 usable data bits). If `sdi_is_data` is `true`, bits 9–10 are also available, giving 21 bits total.

In addition to all [common fields](#6-common-label-fields), DISCRETE labels have no additional required fields. The `ssm` field is always required (as for all types).

> DISCRETE labels do **not** use `data_bits`, `data_is_signed`, `value_resolution`, `value_clamping`, `bcd_digits`, or `ssm_function`.

---

### Complete DISCRETE Example

```json
"irs_disc": {
    "label": "270",
    "data_type": "DISCRETE",
    "description": "IRS Discrete Word 1",
    "sdi": 0,
    "sdi_is_data": false,
    "ssm": "NORMAL_OPERATION",
    "data_init": "0",
    "timing_ms": {
        "min": 250.0,
        "max": 500.0
    },
    "pad_bits": {
        "align_mode": { "bits": "11", "description": "Align Mode / NOT READY" },
        "rev_att":    { "bits": "12", "description": "Reverse Attitude Mode" },
        "nav_mode":   { "bits": "13", "description": "IRS in NAV mode" },
        "set_hdg":    { "bits": "14", "description": "Set HEADING" },
        "att_inv":    { "bits": "15", "description": "Attitude INVALID" },
        "dc_fail":    { "bits": "16", "description": "IRS DC FAIL" },
        "on_dc":      { "bits": "17", "description": "IRS ON DC" },
        "adc_f":      { "bits": "18", "description": "ADC FAULT" },
        "iru_f":      { "bits": "19", "description": "IRU FAULT" },
        "iru_f_ondc": { "bits": "20", "description": "DC Fail on DC" },
        "align_f":    { "bits": "21", "description": "Align Fault" },
        "no_init":    { "bits": "22", "description": "No IRS Initialization" },
        "exc_mot":    { "bits": "23", "description": "Excess Motion ERROR" },
        "adc_iru_f":  { "bits": "24", "description": "ADC/IRU FAULT" },
        "ent_pos":    { "bits": "25", "description": "ENTER Position" },
        "align_sts1": { "bits": "26", "description": "Time to Align 1" },
        "align_sts2": { "bits": "27", "description": "Time to Align 2" },
        "align_sts3": { "bits": "28", "description": "Time to Align 3" },
        "cycle":      { "bits": "29", "description": "IRS CYCLE" }
    }
}
```

After loading, each pad bit becomes an attribute: `my_equip.irs_disc.nav_mode` returns `True` or `False`.

---

## 10. Sub-Schemas

### 10.1 `timing_ms`

Timing parameters for this label, in milliseconds. Both fields are required.

```json
"timing_ms": {
    "min": 100.0,
    "max": 200.0
}
```

| Field | Type | Range | Description |
|-------|------|-------|-------------|
| `min` | number | 0–1000 ms | Minimum transmission period (fastest allowed rate). |
| `max` | number | 0–1000 ms | Maximum transmission period (slowest allowed rate). Also used as the RX timeout threshold: if no word arrives within `max` ms, the label is flagged as timed out. |

Typical values from ARINC 429 Part 1:

| Parameter type | Typical `min` | Typical `max` |
|----------------|:---:|:---:|
| High-rate (attitude, rates) | 10–25 ms | 20–50 ms |
| Medium-rate (speed, heading) | 50–100 ms | 100–200 ms |
| Low-rate (position, wind) | 250 ms | 500 ms |

---

### 10.2 `value_clamping`

Optional engineering-unit limits applied to the label's `value` property. All three fields are required, even when `enable` is `false`.

```json
"value_clamping": {
    "enable": true,
    "min": -180.0,
    "max":  180.0
}
```

| Field | Type | Description |
|-------|------|-------------|
| `enable` | boolean | `true` to activate clamping. When `false`, the `min` and `max` fields are ignored but must still be present. |
| `min` | number | Lower clamp bound in engineering units. |
| `max` | number | Upper clamp bound in engineering units. |

> When `enable` is `false`, set `min` and `max` to `0.0` as a placeholder.

---

### 10.3 `pad_bits`

Named bit-level accessors layered on top of the ARINC 429 word. Each key in this object becomes a **Python attribute** on the label, providing direct bit-read and bit-write access to the underlying 32-bit packet.

```json
"pad_bits": {
    "attribute_name": {
        "bits": "ARINC_bit_position",
        "description": "What this bit represents"
    }
}
```

#### Bit Addressing

Bits are addressed using **ARINC 429 bit numbering** (1–32), where bit 1 is the LSB (first transmitted bit). The valid range for pad bit references is **8–30**:

| Bit range | ARINC field | Notes |
|-----------|-------------|-------|
| 8         | Top of LABEL field | Rarely used |
| 9–10      | SDI field | Only useful when `sdi_is_data` is `true` |
| 11–29     | DATA field | Primary area for DISCRETE labels |
| 30        | SSM bit 30 | Available only when SSM bits are not used for status |

**Single bit** — the attribute returns/accepts a `bool` (`True`/`False`):

```json
"nav_mode": {
    "bits": "13",
    "description": "IRS in NAV mode"
}
```

**Bit range** — specify `"HIGH:LOW"` (MSB first). The attribute returns/accepts an `int`:

```json
"align_status": {
    "bits": "28:26",
    "description": "Alignment status (3 bits)"
}
```

#### Key Rules

- Key names follow the same rules as label keys: letters, digits, and underscores only.
- Each key becomes accessible as `my_equip.<label_key>.<pad_bit_key>` in Python.
- Use `{}` (empty object) when no pad bit access is needed.
- Bit references must not conflict with the label's own data field encoding.

---

## 11. Complete Example

The following is a complete, valid equipment file for a Honeywell Inertial Reference System (IRS). It demonstrates all three label types in a single file — a high-precision BNR latitude, a BCD display-format latitude, and a DISCRETE status word.

### BNR label: `lat` (label 310₈ — Latitude)

Label 310₈ is the standard ARINC 429 IRS latitude output. It uses `sdi_is_data: true` to extend magnitude resolution to 20 bits (the maximum for a signed BNR). The resolution of `90 / 2^19 ≈ 0.000172°` corresponds to approximately 19 metres at the equator.

### BCD label: `lat_bcd` (label 010₈ — Latitude BCD)

Label 010₈ is the companion BCD latitude output for legacy display systems. `sdi_is_data: true` is again used to allow `bcd_digits: 5.25` (21 total data bits). The `ssm_function: "SYSTEM_STATUS"` keeps the SSM bits as standard validity flags; the `ssm` field is therefore required.

### DISCRETE label: `irs_disc` (label 270₈ — IRS Discrete Word 1)

Label 270₈ carries 19 independent boolean flags reporting IRS alignment progress, faults, and operating mode. Each bit is named via `pad_bits` and becomes a boolean Python attribute on the label object (e.g. `c_irs.irs_disc.nav_mode`).

---

```json
{
    "brand": "Honeywell",
    "name": "c_irs",
    "description": "Inertial Reference System",
    "note": "CENTER",

    "labels": {

        "lat": {
            "label": "310",
            "data_type": "BNR",
            "description": "Latitude",
            "sdi": 0,
            "sdi_is_data": true,
            "data_bits": 20,
            "data_is_signed": true,
            "value_resolution": 0.000171661376953125,
            "ssm": "NORMAL_OPERATION",
            "data_init": "0",
            "timing_ms": {
                "min": 100.0,
                "max": 200.0
            },
            "value_clamping": {
                "enable": true,
                "min": -180.0,
                "max": 180.0
            },
            "pad_bits": {}
        },

        "lat_bcd": {
            "label": "10",
            "data_type": "BCD",
            "description": "Latitude",
            "sdi": 0,
            "sdi_is_data": true,
            "bcd_digits": 5.25,
            "ssm_function": "SYSTEM_STATUS",
            "ssm": "NORMAL_OPERATION",
            "value_resolution": 1.0,
            "data_init": "0",
            "timing_ms": {
                "min": 250.0,
                "max": 500.0
            },
            "value_clamping": {
                "enable": true,
                "min": -90.0,
                "max": 90.0
            },
            "pad_bits": {}
        },

        "irs_disc": {
            "label": "270",
            "data_type": "DISCRETE",
            "description": "IRS Discrete Word 1",
            "sdi": 0,
            "sdi_is_data": false,
            "ssm": "NORMAL_OPERATION",
            "data_init": "0",
            "timing_ms": {
                "min": 250.0,
                "max": 500.0
            },
            "pad_bits": {
                "align_mode": { "bits": "11", "description": "Align Mode / NOT READY" },
                "rev_att":    { "bits": "12", "description": "Reverse Attitude Mode" },
                "nav_mode":   { "bits": "13", "description": "IRS in NAV mode" },
                "set_hdg":    { "bits": "14", "description": "Set HEADING" },
                "att_inv":    { "bits": "15", "description": "Attitude INVALID" },
                "dc_fail":    { "bits": "16", "description": "IRS DC FAIL" },
                "on_dc":      { "bits": "17", "description": "IRS ON DC" },
                "adc_f":      { "bits": "18", "description": "ADC FAULT" },
                "iru_f":      { "bits": "19", "description": "IRU FAULT" },
                "iru_f_ondc": { "bits": "20", "description": "DC Fail on DC" },
                "align_f":    { "bits": "21", "description": "Align Fault" },
                "no_init":    { "bits": "22", "description": "No IRS Initialization" },
                "exc_mot":    { "bits": "23", "description": "Excess Motion ERROR" },
                "adc_iru_f":  { "bits": "24", "description": "ADC/IRU FAULT" },
                "ent_pos":    { "bits": "25", "description": "ENTER Position" },
                "align_sts1": { "bits": "26", "description": "Time to Align 1" },
                "align_sts2": { "bits": "27", "description": "Time to Align 2" },
                "align_sts3": { "bits": "28", "description": "Time to Align 3" },
                "cycle":      { "bits": "29", "description": "IRS CYCLE" }
            }
        }
    }
}
```

---

## 12. Field Reference Summary

### Top-Level Fields

| Field | Type | Required | Constraint |
|-------|------|:---:|------------|
| `brand` | string | yes | Any string |
| `name` | string | yes | Letters, digits, underscores only |
| `description` | string | yes | Any string |
| `note` | string | no | Any string |
| `labels` | object | yes | ≥ 1 entry; keys must be letters, digits, underscores |

---

### Common Label Fields (all types)

| Field | Type | Required | Valid values |
|-------|------|:---:|---|
| `label` | string | yes | Octal `"0"`–`"377"` |
| `data_type` | string | yes | `"BNR"`, `"BCD"`, `"DISCRETE"` |
| `channel_direction` | string | no (obsolete) | `"TX"`, `"RX"`; the port gives the direction |
| `description` | string | yes | Any string |
| `sdi` | integer | yes | `0`, `1`, `2`, `3` |
| `sdi_is_data` | boolean | yes | `true`, `false` |
| `ssm` | string | see type | `"NORMAL_OPERATION"`, `"FAILURE_WARNING"`, `"NO_COMP_DATA"`, `"FUNCTION_TEST"` |
| `data_init` | string | yes | Decimal, float, `"0x…"`, `"0b…"` |
| `timing_ms` | object | yes | `{ "min": float, "max": float }` — both 0–1000 ms |
| `pad_bits` | object | yes | `{}` or named bit accessor entries |

---

### BNR-Only Fields

| Field | Type | Required | Valid values |
|-------|------|:---:|---|
| `data_bits` | integer | yes | `1` to max (see [Section 7 table](#data_bits-integer-required-for-bnr)) |
| `data_is_signed` | boolean | yes | `true`, `false` |
| `value_resolution` | number | yes | Any positive number |
| `value_clamping` | object | yes | `{ "enable": bool, "min": float, "max": float }` |

---

### BCD-Only Fields

| Field | Type | Required | Valid values |
|-------|------|:---:|---|
| `bcd_digits` | number or string | yes | `1.0`–`5.75` (float) or `"1"`–`"344444"` (string) |
| `ssm_function` | string | yes | `"SYSTEM_STATUS"`, `"DIGIT_EXTENSION"`, `"DATA_SIGN"` |
| `value_resolution` | number | yes | Any positive number |
| `value_clamping` | object | yes | `{ "enable": bool, "min": float, "max": float }` |
| `ssm` | string | only when `ssm_function` is `"SYSTEM_STATUS"` | `"NORMAL_OPERATION"`, `"FAILURE_WARNING"`, `"NO_COMP_DATA"`, `"FUNCTION_TEST"` |

---

### `pad_bits` Entry Fields

| Field | Type | Required | Valid values |
|-------|------|:---:|---|
| `bits` | string | yes | Single bit: `"8"`–`"30"` — Range: `"HIGH:LOW"` where both are in 8–30 |
| `description` | string | yes | Any string |

---

## See Also

- [What is ARINC 429?](arinc-intro) — Physical layer, word structure, and data type encoding rules
- [Standard Labels Reference](arinc-standard-labels) — Full label code table for all standard ARINC 429 parameters
- [Logic API Reference](arinc-logic-api) — Python API for reading and writing label values in logic files
- [Equipment Editor](equipment-editor) — creating and editing equipment files in Aviologic
