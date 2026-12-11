> **Who this reference is for:** This document is for writers of **logic files** — the `.py` files loaded by the Logic Blocks system in Aviologic. If your logic script needs to create, read, or write ARINC 429 label objects in Python (for example, to build a custom simulation source or process received bus data), this is the API reference you need.

# ARINC 429 Library — API Reference

> **Scope:** This document covers the Python `arinc_lib` library — creating label objects, using the factory function, standalone helper functions, and all relevant enums.  
> Equipment-file editing (`ArincEquip`, `ArincEquipFile`, `ArincEquipValidator`) is documented in the [Equipment File Format](arinc-equipment-file-format) reference.

---

## Table of Contents

1. [Public Imports](#1-public-imports)
2. [Enums](#2-enums)
   - 2.1 [ArincLabelBase.Type](#21-arinclabelbasetype)
   - 2.2 [ArincLabelBase.ChnlDir](#22-arinclabelbasechnldir)
   - 2.3 [ArincLabelBNR.SSM](#23-arinclabelbnrssm)
   - 2.4 [ArincLabelBCD.SSMFunc](#24-arinclabelbcdssmfunc)
   - 2.5 [ArincLabelBCD.SSM](#25-arinclabelbcdssm)
   - 2.6 [ArincLabelBCD.SSMSign](#26-arinclabelbcdssmsign)
   - 2.7 [ArincLabelDISCRETE.SSM](#27-arinclabeldiscretessm)
   - 2.8 [ArincChannelEnum](#28-arincchannelenum)
3. [Label Types](#3-label-types)
   - 3.1 [ArincLabelBNR](#31-arinclabelbnr)
   - 3.2 [ArincLabelBCD](#32-arinclabelbcd)
   - 3.3 [ArincLabelDISCRETE](#33-arinclabeldiscrete)
4. [ArincLabel Factory](#4-arinclabel-factory)
5. [ArincLabelBase — Static Helper Functions](#5-arinclabelbase--static-helper-functions)
   - 5.1 [Packet Packing](#51-packet-packing)
   - 5.2 [Packet Unpacking](#52-packet-unpacking)
   - 5.3 [Data Initialization String Parser](#53-data-initialization-string-parser)
   - 5.4 [Low-Level Utilities](#54-low-level-utilities)

---

## 1. Public Imports

```python
from resources.libs.arinc_lib import arinc_lib

arinc_lib.ArincLabel        # Label factory + nested class aliases
arinc_lib.ArincEquip        # Equipment file loader (documented separately)
arinc_lib.ArincChannelEnum  # Channel configuration enums
```

The three label type classes are accessible directly or through `ArincLabel` aliases:

| Direct class | ArincLabel alias |
|---|---|
| `ArincLabelBNR` | `ArincLabel.BNR` |
| `ArincLabelBCD` | `ArincLabel.BCD` |
| `ArincLabelDISCRETE` | `ArincLabel.DISCRETE` |
| `ArincLabelBase` | `ArincLabel.Base` |

> **Preferred path:** Use `ArincLabel.create(specs)` (the factory) for all normal use. Instantiate classes directly only when building labels programmatically without a specs dictionary.

---

## 2. Enums

All enums use `FastEnum` as their metaclass. Members are accessed by name via bracket notation (`MyEnum["NAME"]`) or via attribute (`MyEnum.NAME`). The `.value` attribute returns the underlying integer and `.name` returns the member's string name.

### 2.1 ArincLabelBase.Type

Label data-encoding type. Used internally and exposed via `get_types_list()`.

| Member | Value | Description |
|---|---|---|
| `BNR` | `0` | Binary Numeric Representation |
| `BCD` | `1` | Binary Coded Decimal |
| `DISCRETE` | `2` | Discrete bit-field word |

```python
ArincLabelBase.get_types_list()   # → ["BNR", "BCD", "DISCRETE"]
```

### 2.2 ArincLabelBase.ChnlDir

Channel direction. Not used by equipment files any more: the card's port gives the direction.

| Member | Value | Description |
|---|---|---|
| `TX` | `0` | Transmit channel |
| `RX` | `1` | Receive channel |

```python
ArincLabelBase.get_chnl_dir_list()  # → ["TX", "RX"]
```

### 2.3 ArincLabelBNR.SSM

Sign/Status Matrix for BNR labels, as defined in ARINC 429 Part 1.

| Member | Value | Meaning |
|---|---|---|
| `FAILURE_WARNING` | `0` | Data source equipment has detected a failure |
| `NO_COMP_DATA` | `1` | No computed data available |
| `FUNCTION_TEST` | `2` | Data source is in test mode |
| `NORMAL_OPERATION` | `3` | Data is valid and represents normal operation |

```python
ArincLabelBNR.get_ssm_list()
# → ["FAILURE_WARNING", "NO_COMP_DATA", "FUNCTION_TEST", "NORMAL_OPERATION"]
```

### 2.4 ArincLabelBCD.SSMFunc

Controls how the SSM field (bits 29–30) is used within a BCD label.

| Member | Value | Meaning |
|---|---|---|
| `SYSTEM_STATUS` | `0` | SSM carries the standard status code (see `ArincLabelBCD.SSM`) |
| `DIGIT_EXTENSION` | `1` | SSM bits are used as 2 additional data bits, extending the BCD field by half a digit |
| `DATA_SIGN` | `2` | SSM bit 29 encodes the sign of the value (`PLUS`/`MINUS` from `SSMSign`) |

```python
ArincLabelBCD.get_ssm_function_list()
# → ["SYSTEM_STATUS", "DIGIT_EXTENSION", "DATA_SIGN"]
```

> When `ssm_function=DIGIT_EXTENSION`, the SSM field **cannot** carry status information — the two bits are consumed by the BCD digit extension. When `ssm_function=DATA_SIGN`, SSM bits carry `SSMSign.PLUS` (0) or `SSMSign.MINUS` (3); values 1 and 2 are invalid.

### 2.5 ArincLabelBCD.SSM

Standard status codes for BCD labels when `ssm_function=SYSTEM_STATUS`.

| Member | Value |
|---|---|
| `NORMAL_OPERATION` | `0` |
| `NO_COMP_DATA` | `1` |
| `FUNCTION_TEST` | `2` |
| `FAILURE_WARNING` | `3` |

```python
ArincLabelBCD.get_ssm_list()
# → ["NORMAL_OPERATION", "NO_COMP_DATA", "FUNCTION_TEST", "FAILURE_WARNING"]
```

### 2.6 ArincLabelBCD.SSMSign

Sign encoding for BCD labels with `ssm_function=DATA_SIGN`. Multiple aliases share the same integer value to cover common directional conventions.

| Member(s) | Value | Typical Use |
|---|---|---|
| `PLUS`, `NORTH`, `EAST`, `RIGHT`, `TO`, `ABOVE` | `0` | Positive direction |
| `MINUS`, `SOUTH`, `WEST`, `LEFT`, `FROM`, `BELOW` | `3` | Negative direction |

> Only values `0` and `3` are valid. Any other SSM value when `ssm_function=DATA_SIGN` is treated as "NOT VALID" per the ARINC 429 BCD SSM lookup table.

### 2.7 ArincLabelDISCRETE.SSM

Sign/Status Matrix for discrete labels.

| Member | Value |
|---|---|
| `NORMAL_OPERATION` | `0` |
| `NO_COMP_DATA` | `1` |
| `FUNCTION_TEST` | `2` |
| `FAILURE_WARNING` | `3` |

```python
ArincLabelDISCRETE.get_ssm_list()
# → ["NORMAL_OPERATION", "NO_COMP_DATA", "FUNCTION_TEST", "FAILURE_WARNING"]
```

### 2.8 ArincChannelEnum

Container class for channel configuration enums. All three enums are nested inside it.

#### ArincChannelEnum.Speed

| Member | Value | Description |
|---|---|---|
| `S12_KHZ` | `0` | Low-speed bus (12.5 kHz) |
| `S100_KHZ` | `1` | High-speed bus (100 kHz) |
| `S50_KHZ` | `2` | Medium-speed bus (50 kHz) |

#### ArincChannelEnum.Mode

| Member | Value | Description |
|---|---|---|
| `TX_TIMETABLE` | `0` | TX channel driven by a timetable schedule |
| `TX_MANUAL` | `1` | TX channel driven by manual/software trigger |
| `RX_NORMAL` | `2` | RX channel in normal operation mode |
| `RX_RAW` | `3` | RX channel receiving raw unprocessed packets |

#### ArincChannelEnum.Direction

| Member | Value |
|---|---|
| `TX` | `0` |
| `RX` | `1` |

#### Static helpers

```python
ArincChannelEnum.get_speed_list()         # → ["S12_KHZ", "S100_KHZ", "S50_KHZ"]
ArincChannelEnum.parse_speed("S100_KHZ") # → ArincChannelEnum.Speed.S100_KHZ

ArincChannelEnum.get_tx_mode_list()       # → ["TX_TIMETABLE", "TX_MANUAL"]
ArincChannelEnum.get_rx_mode_list()       # → ["RX_NORMAL", "RX_RAW"]
ArincChannelEnum.parse_mode("RX_NORMAL") # → ArincChannelEnum.Mode.RX_NORMAL
```

---

## 3. Label Types

### Common Concepts

#### ARINC 429 Word Layout

Every label object wraps a 32-bit ARINC 429 word. The field positions are fixed by the standard:

```
 Bit:  32  31  30  29  28 ........... 11  10   9   8   7 .......... 1
       PAR  SSM      DATA (19 bits)          SDI      LABEL (8 bits)
            [29:30]  [10:28]                 [8:9]    [1:7]
```

The library uses 0-based bit indexing internally (`PACKET_ID_POS = 0` … `PACKET_PARITY_POS = 31`), which corresponds to ARINC bit positions 1–32 shifted by one.

#### Data Field Alignment

BNR and BCD data fields are **left-aligned** within the available data bits — the MSB of the data sits immediately below the SSM field (at bit 28), and any unused low bits become padding. DISCRETE data is **right-aligned** — the LSB of the data sits at bit 10 (or bit 8 when `sdi_is_data=True`), occupying all available bits up to bit 28 without padding.

#### SDI as Data (`sdi_is_data`)

When `sdi_is_data=True`, the SDI field (bits 8–9) is folded into the data field, adding 2 extra data bits. In this mode the SDI value is no longer used as a Source/Destination Identifier and the label ID (`id`) is just the label number without the SDI suffix.

#### `pad_bits_attr` Format

Any label type accepts a `pad_bits_attr` dictionary that defines named attributes mapped to specific bits in the ARINC word. These become live descriptors on the label object, reading and writing directly from/to the raw packet.

```python
pad_bits_attr = {
    "attr_name": {
        "bits": "N",       # Single bit: ARINC bit position, 1-based (1–32)
        "description": ""  # Optional, metadata only — ignored by the library
    },
    "multi_attr": {
        "bits": "N:M",     # Bit range: high:low (1-based, high > low)
    },
}
```

- **Single bit (`"N"`):** Descriptor getter returns `bool`; setter accepts `bool | int`.
- **Bit range (`"N:M"`):** Descriptor getter returns `int` (value extracted from bits M through N); setter accepts `int`.
- The `"description"` key is optional metadata and is not used by the library at runtime.
- Attribute names must not collide with existing class attributes (e.g. `"packet"`, `"value"`). A collision raises `Exception: pad_bits: The name "..." is reserved`.

---

### 3.1 ArincLabelBNR

Binary Numeric Representation label. Stores a signed or unsigned integer in two's complement format, left-aligned within the data field. The engineering value is `data × resolution`.

#### Constructor

```python
ArincLabelBNR(
    label_octal:     int,
    data_bits:       int,
    value_range_max: float | None,
    value_range_min: float | None,
    timing_ms_max:   float,
    timing_ms_min:   float,
    is_signed:       bool = True,
    resolution:      float = 1.0,
    sdi_is_data:     bool = False,
    sdi_init:        int = 0,
    ssm_init:        ArincLabelBNR.SSM = ArincLabelBNR.SSM.NORMAL_OPERATION,
    data_init:       str = "",
    pad_bits_attr:   dict = {},
)
```

| Parameter | Type | Default | Description |
|---|---|---|---|
| `label_octal` | `int` | — | ARINC label number in **octal** representation (e.g. `203` for octal 203). Valid range: `0`–`377`. Must contain only digits `0`–`7`. Raises `ValueError` if invalid. |
| `data_bits` | `int` | — | Number of **magnitude** bits, **not** counting the sign bit. When `is_signed=True` the library adds 1 internally, so the actual field width is `data_bits + 1`. |
| `value_range_max` | `float \| None` | — | Upper clamping limit in engineering units. Pass `None` to disable clamping. Currently stored but clamping enforcement is the caller's responsibility. |
| `value_range_min` | `float \| None` | — | Lower clamping limit. Pass `None` to disable clamping. |
| `timing_ms_max` | `float` | — | Maximum expected label period in milliseconds. Used as the RX timeout threshold. |
| `timing_ms_min` | `float` | — | Minimum expected label period in milliseconds. |
| `is_signed` | `bool` | `True` | When `True`, the MSB of the data field is interpreted as a two's complement sign bit. When `False`, the full `data_bits` field is unsigned. |
| `resolution` | `float` | `1.0` | LSB weight in engineering units. `value = data × resolution`. |
| `sdi_is_data` | `bool` | `False` | When `True`, the 2 SDI bits (bits 8–9) are included in the data field, extending it by 2 bits. |
| `sdi_init` | `int` | `0` | Initial SDI field value (`0`–`3`). Used as the Source/Destination Identifier when `sdi_is_data=False`. |
| `ssm_init` | `ArincLabelBNR.SSM` | `NORMAL_OPERATION` | Initial SSM state packed into the label word at construction. |
| `data_init` | `str` | `""` | Initial data value as a formatted string. Empty string is equivalent to `0`. Accepts `"0xFF"` (hex), `"0b1010"` (binary), `"255"` (decimal integer), or `"1.5"` (float, interpreted as engineering value). See [§5.3](#53-data-initialization-string-parser). |
| `pad_bits_attr` | `dict` | `{}` | Named bit-field attribute definitions. See [pad_bits_attr format](#common-concepts). |

**Maximum data bits** (magnitude bits, excluding sign):

```python
ArincLabelBNR.get_max_data_size(sdi_is_data=False, is_signed=True)  # → 18
ArincLabelBNR.get_max_data_size(sdi_is_data=True,  is_signed=True)  # → 20
ArincLabelBNR.get_max_data_size(sdi_is_data=False, is_signed=False) # → 19
ArincLabelBNR.get_max_data_size(sdi_is_data=True,  is_signed=False) # → 21
```

#### Key Properties

| Property | Type | Access | Description |
|---|---|---|---|
| `value` | `float` | R/W | Engineering value: `data × resolution`. Setter writes `int(value / resolution)` into the data field, left-aligned. |
| `data` | `int` | R | Raw sign-extended integer from the data field. |
| `ssm` | `int` | R/W | Raw SSM field value (`0`–`3`). |
| `ssm_str` | `str` | R | SSM member name string (e.g. `"NORMAL_OPERATION"`). |
| `ssm_enum` | `ArincLabelBNR.SSM` | R | SSM as a `FastEnum` member. |
| `packet` | `int` | R/W | Raw 32-bit ARINC word. The setter preserves the label ID, SDI (when `sdi_is_data=False`), and parity bit — only the data, SSM, and (when applicable) SDI fields are overwritten. |
| `sdi` | `int` | R/W | SDI field value. The setter is a no-op when `sdi_is_data=False`. |
| `id` | `int` | R | Numeric label identifier. When `sdi_is_data=False`, the SDI value is encoded in bits 8–9 of the ID. |
| `id_as_string` | `str` | R | Human-readable ID: `"NNN"` (octal) when `sdi_is_data=True`, or `"NNN:S"` with SDI suffix otherwise. |
| `timing` | `tuple[float, float]` | R | `(timing_ms_max, timing_ms_min)`. |
| `is_timeout` | `bool` | R | `True` if no packet was received within `timing_ms_max`. Updated by `update_timeout()`. |
| `enable` | `bool` | R/W | Label enable flag. Setting is silently ignored when the label is locked by its parent equipment. |
| `timestamp` | `float` | R | Hardware-measured period between the last two received packets, in milliseconds. |

#### Example

Baro-corrected altitude — Label 203 (octal), signed 12-bit, 4 ft/bit resolution:

```python
from resources.libs.arinc_lib.arinc_label.arinc_label_bnr import ArincLabelBNR

altitude = ArincLabelBNR(
    label_octal=203,
    data_bits=12,              # 12 magnitude bits + 1 sign bit = 13 bits total
    value_range_max=131072.0,  # ft
    value_range_min=-4096.0,   # ft
    timing_ms_max=100.0,
    timing_ms_min=80.0,
    is_signed=True,
    resolution=4.0,            # 4 ft per LSB
    sdi_is_data=False,
    sdi_init=0,
    ssm_init=ArincLabelBNR.SSM.NORMAL_OPERATION,
)

altitude.value = 35000.0       # set engineering value
print(altitude.value)          # → 35000.0
print(altitude.ssm_str)        # → "NORMAL_OPERATION"
print(f"0x{altitude.packet:08X}")  # raw 32-bit word
```

---

### 3.2 ArincLabelBCD

Binary Coded Decimal label. Each decimal digit is stored as a group of 1–4 bits. The data field is left-aligned (MSB digit adjacent to the SSM field, padding bits at the low end). The engineering value is the decoded decimal number multiplied by `resolution`.

#### Constructor

```python
ArincLabelBCD(
    label_octal:    int,
    bcd_digits:     float | str,
    value_range_max: float | None,
    value_range_min: float | None,
    timing_ms_max:  float,
    timing_ms_min:  float,
    ssm_function:   ArincLabelBCD.SSMFunc = ArincLabelBCD.SSMFunc.SYSTEM_STATUS,
    resolution:     float = 1.0,
    sdi_is_data:    bool = False,
    sdi_init:       int = 0,
    ssm_init:       ArincLabelBCD.SSMSign = ArincLabelBCD.SSMSign.PLUS,
    data_init:      str = "",
    pad_bits_attr:  dict = {},
)
```

| Parameter | Type | Default | Description |
|---|---|---|---|
| `label_octal` | `int` | — | ARINC label number in octal. Valid range `0`–`377`. |
| `bcd_digits` | `float \| str` | — | BCD digit configuration. Defines the number of BCD digits and the bit-width of each. Two formats accepted — see [bcd_digits format](#bcd_digits-format) below. |
| `value_range_max` | `float \| None` | — | Upper clamping limit in engineering units. `None` disables clamping. |
| `value_range_min` | `float \| None` | — | Lower clamping limit. `None` disables clamping. |
| `timing_ms_max` | `float` | — | Maximum expected label period in milliseconds (RX timeout threshold). |
| `timing_ms_min` | `float` | — | Minimum expected label period in milliseconds. |
| `ssm_function` | `ArincLabelBCD.SSMFunc` | `SYSTEM_STATUS` | Determines how the SSM bits (29–30) are used. See [SSMFunc](#24-arinclabelbcdssmfunc). |
| `resolution` | `float` | `1.0` | LSB weight per least-significant BCD digit. `value = decoded_bcd × resolution`. |
| `sdi_is_data` | `bool` | `False` | When `True`, SDI bits 8–9 extend the data field by 2 bits. |
| `sdi_init` | `int` | `0` | Initial SDI value (`0`–`3`). |
| `ssm_init` | `ArincLabelBCD.SSMSign` | `SSMSign.PLUS` | Initial SSM. Use `SSMSign` members when `ssm_function=DATA_SIGN`; use `SSM` members when `ssm_function=SYSTEM_STATUS`. Both share compatible integer values when initialized to `NORMAL_OPERATION`/`PLUS` (both = `0`). |
| `data_init` | `str` | `""` | Initial data value as a formatted string. When a float string is given, it is decoded as an engineering value and encoded into the BCD field. See [§5.3](#53-data-initialization-string-parser). |
| `pad_bits_attr` | `dict` | `{}` | Named bit-field attribute definitions. See [pad_bits_attr format](#common-concepts). |

#### `bcd_digits` Format

The `bcd_digits` parameter specifies how many BCD digits exist and how many bits each digit occupies. Two formats are supported.

---

**Option 1 — String of digit widths (flexible)**

A string where each character (`"1"`–`"4"`) is the bit-width of one BCD digit, ordered from most-significant to least-significant digit.

| `bcd_digits` string | Digit layout (MSB → LSB) | Total bits | Max representable value |
|---|---|---|---|
| `"4"` | `[4]` | 4 | 9 |
| `"44"` | `[4, 4]` | 8 | 99 |
| `"444"` | `[4, 4, 4]` | 12 | 999 |
| `"3333"` | `[3, 3, 3, 3]` | 12 | 7777 (each digit 0–7) |
| `"144"` | `[1, 4, 4]` | 9 | Max 1,9,9 |
| `"244"` | `[2, 4, 4]` | 10 | Max 3,9,9 |

- String length must be 1–6 characters.
- Each character must be `"1"`, `"2"`, `"3"`, or `"4"`.
- The total bit count must not exceed `get_max_data_bits(sdi_is_data, ssm_function)`.

---

**Option 2 — Float shorthand (standard nibble-based)**

A float between `1.0` and `5.75` where:
- **Integer part** = number of standard 4-bit (full nibble) BCD digits.
- **Fractional part × 4** = bit-width of an additional most-significant digit (when non-zero).

The float is converted to an Option 1 string internally.

| `bcd_digits` float | Equivalent string | Digit layout | Total bits |
|---|---|---|---|
| `1.0` | `"4"` | `[4]` | 4 |
| `2.0` | `"44"` | `[4, 4]` | 8 |
| `3.0` | `"444"` | `[4, 4, 4]` | 12 |
| `4.0` | `"4444"` | `[4, 4, 4, 4]` | 16 |
| `4.25` | `"14444"` | `[1, 4, 4, 4, 4]` | 17 |
| `4.5` | `"24444"` | `[2, 4, 4, 4, 4]` | 18 |
| `4.75` | `"34444"` | `[3, 4, 4, 4, 4]` | 19 |
| `5.0` | `"44444"` | `[4, 4, 4, 4, 4]` | 20 |

> Option 2 is less flexible — all digits except the optional MSB partial digit are full 4-bit nibbles. For a layout like `"3333"` (four 3-bit digits), Option 1 must be used.

#### SSMFunc Interaction with Available Bits

| `ssm_function` | `sdi_is_data=False` | `sdi_is_data=True` |
|---|---|---|
| `SYSTEM_STATUS` | 19 bits | 21 bits |
| `DIGIT_EXTENSION` | 21 bits | 23 bits |
| `DATA_SIGN` | 19 bits (SSM used for sign) | 21 bits |

```python
ArincLabelBCD.get_max_data_bits(sdi_is_data=False, ssm_function=ArincLabelBCD.SSMFunc.SYSTEM_STATUS)   # → 19
ArincLabelBCD.get_max_data_bits(sdi_is_data=False, ssm_function=ArincLabelBCD.SSMFunc.DIGIT_EXTENSION) # → 21
ArincLabelBCD.get_max_digits(sdi_is_data=False, ssm_function=ArincLabelBCD.SSMFunc.SYSTEM_STATUS)      # → 4.75
```

#### Key Properties

| Property | Type | Access | Description |
|---|---|---|---|
| `value` | `float` | R/W | Decoded BCD engineering value. When `ssm_function=DATA_SIGN` the sign from SSM is applied automatically (negative when SSM = `MINUS`). Setter encodes the float into BCD digits and, if `DATA_SIGN`, sets the SSM sign bit. |
| `data` | `int` | R | BCD-as-decimal display value. The raw BCD nibbles are formatted as if they were decimal digits. For example, a packet encoding digits `1,0,8,0,0` returns `10800`. |
| `ssm` | `int` | R/W | Raw SSM field value. |

#### Example

VOR frequency — Label 104 (octal), 5 BCD digits (MSB = 2 bits), resolution 0.01 MHz:

```python
from resources.libs.arinc_lib.arinc_label.arinc_label_bcd import ArincLabelBCD

vor_freq = ArincLabelBCD(
    label_octal=104,
    bcd_digits=4.5,            # "24444": [2,4,4,4,4] bits → 5 digits, 18 bits total
    value_range_max=117.95,    # MHz
    value_range_min=108.00,    # MHz
    timing_ms_max=100.0,
    timing_ms_min=80.0,
    ssm_function=ArincLabelBCD.SSMFunc.SYSTEM_STATUS,
    resolution=0.01,           # 0.01 MHz per LSB
    sdi_is_data=False,
    sdi_init=0,
    ssm_init=ArincLabelBCD.SSM.NORMAL_OPERATION,
)

vor_freq.value = 108.00
print(vor_freq.value)   # → 108.0
print(vor_freq.data)    # → 10800  (BCD digits 1,0,8,0,0 shown as decimal)
```

Signed barometric pressure — 3 BCD digits with sign:

```python
baro = ArincLabelBCD(
    label_octal=235,
    bcd_digits="444",                        # three 4-bit digits
    value_range_max=1100.0,
    value_range_min=-1100.0,
    timing_ms_max=500.0,
    timing_ms_min=200.0,
    ssm_function=ArincLabelBCD.SSMFunc.DATA_SIGN,
    resolution=0.1,
    ssm_init=ArincLabelBCD.SSMSign.PLUS,
)

baro.value = -1013.2                         # negative: sets SSM to MINUS
print(baro.value)   # → -1013.2
```

---

### 3.3 ArincLabelDISCRETE

Discrete word label. The entire usable data field (bits 10–28, optionally 8–28 with `sdi_is_data`) carries individual discrete bits or multi-bit fields. Data is **right-aligned** — the LSB sits at bit 10 (or bit 8), with no padding. Named bit attributes (via `pad_bits_attr`) are the primary way to access individual bits by name.

#### Constructor

```python
ArincLabelDISCRETE(
    label_octal:   int,
    timing_ms_max: float,
    timing_ms_min: float,
    sdi_is_data:   bool = False,
    sdi_init:      int = 0,
    ssm_init:      ArincLabelDISCRETE.SSM = ArincLabelDISCRETE.SSM.NORMAL_OPERATION,
    data_init:     str = "",
    pad_bits_attr: dict = {},
)
```

| Parameter | Type | Default | Description |
|---|---|---|---|
| `label_octal` | `int` | — | ARINC label number in octal. Valid range `0`–`377`. |
| `timing_ms_max` | `float` | — | Maximum expected label period in milliseconds (RX timeout threshold). |
| `timing_ms_min` | `float` | — | Minimum expected label period in milliseconds. |
| `sdi_is_data` | `bool` | `False` | When `True`, SDI bits 8–9 are included in the data field (21 bits total instead of 19). |
| `sdi_init` | `int` | `0` | Initial SDI field value (`0`–`3`). |
| `ssm_init` | `ArincLabelDISCRETE.SSM` | `NORMAL_OPERATION` | Initial SSM value. |
| `data_init` | `str` | `""` | Initial data as a formatted string. Accepts `"0xFF"`, `"0b…"`, or decimal integer string. **Float strings are not accepted** — passing a float string (e.g. `"1.5"`) raises `ArincLabelBase.ValueInvalidException`. |
| `pad_bits_attr` | `dict` | `{}` | Named bit-field attribute definitions. See [pad_bits_attr format](#common-concepts). This is the recommended way to address individual discrete bits. |

**Maximum data bits:**

```python
ArincLabelDISCRETE.get_max_data_size(sdi_is_data=False)  # → 19
ArincLabelDISCRETE.get_max_data_size(sdi_is_data=True)   # → 21
```

#### Key Properties

| Property | Type | Access | Description |
|---|---|---|---|
| `value` | `int` | R/W | Raw integer value of all data bits. Getter returns the right-shifted integer. Setter writes the integer back into the data field. Use this to write the full word at once; use `pad_bits_attr` named attributes to address individual bits. |
| `data` | `int` | R | Same as `value` getter. The `data` setter is a **no-op** — use `value` setter or named attributes to write. |
| `ssm` | `int` | R/W | Raw SSM field value. |
| `ssm_str` | `str` | R | SSM member name string. |
| `ssm_enum` | `ArincLabelDISCRETE.SSM` | R | SSM as a `FastEnum` member. |

#### Example

Gear and flap status — Label 270 (octal) with named bit attributes:

```python
from resources.libs.arinc_lib.arinc_label.arinc_label_disc import ArincLabelDISCRETE

gear_flap = ArincLabelDISCRETE(
    label_octal=270,
    timing_ms_max=100.0,
    timing_ms_min=80.0,
    sdi_is_data=False,
    sdi_init=0,
    ssm_init=ArincLabelDISCRETE.SSM.NORMAL_OPERATION,
    pad_bits_attr={
        "nose_gear_down":   {"bits": "11", "description": "Nose gear down and locked"},
        "left_gear_down":   {"bits": "12", "description": "Left main gear down and locked"},
        "right_gear_down":  {"bits": "13", "description": "Right main gear down and locked"},
        "flap_position":    {"bits": "18:14", "description": "Flap position code (5 bits)"},
    },
)

# Write individual named bits
gear_flap.nose_gear_down  = True
gear_flap.left_gear_down  = True
gear_flap.right_gear_down = True
gear_flap.flap_position   = 15   # integer value for the 5-bit field

print(gear_flap.nose_gear_down)   # → True
print(gear_flap.flap_position)    # → 15
```

---

## 4. ArincLabel Factory

`ArincLabel.create()` is the primary factory for building label objects from a specification dictionary. It is used internally by `ArincEquip` and should be preferred over direct class instantiation whenever a dictionary-based workflow is in use.

### Signature

```python
@staticmethod
ArincLabel.create(
    specs:     dict,
    type_name: str = None,
) -> ArincLabelBNR | ArincLabelBCD | ArincLabelDISCRETE
```

| Parameter | Type | Default | Description |
|---|---|---|---|
| `specs` | `dict` | — | Label specification dictionary. Required keys depend on `"data_type"`. See formats below. |
| `type_name` | `str \| None` | `None` | Name for the dynamically created class wrapping the label. Each call to `create()` returns an instance of a **new unique subclass** — this is required because `pad_bits_attr` descriptors are set on the class, not the instance. When `None`, the name is auto-generated as `"ALBNR_<timestamp>"`, `"ALBCD_<timestamp>"`, or `"ALDISCRETE_<timestamp>"`. Pass an explicit name when you need stable, predictable type names. |

**Raises:** `ArincLabel.UnknownTypeException` if `specs["data_type"]` is not one of `"BNR"`, `"BCD"`, `"DISCRETE"`.

> **Why unique types?** Because `pad_bits_attr` descriptors are installed on the class with `setattr(cls, name, descriptor)`. If two labels shared the same base class, their pad bit descriptors would overwrite each other. By creating a fresh subclass per label, each label owns its own descriptor namespace.

### BNR Specs Dictionary

```python
{
    "data_type":       "BNR",
    "label":           203,            # int or octal string (e.g. "310"), converted with int()
    "data_bits":       12,
    "value_clamping":  {
        "enable": True,
        "max":    131072.0,
        "min":    -4096.0,
    },
    "timing_ms":       {"max": 100.0, "min": 80.0},
    "data_is_signed":  True,
    "value_resolution": 4.0,
    "sdi_is_data":     False,
    "sdi":             0,
    "ssm":             "NORMAL_OPERATION",   # ArincLabelBNR.SSM member name
    "data_init":       "",
    "pad_bits":        {},
}
```

- When `"value_clamping"."enable"` is `False`, `value_range_max` and `value_range_min` are both set to `None`.

### BCD Specs Dictionary

```python
{
    "data_type":        "BCD",
    "label":            104,
    "bcd_digits":       4.5,           # float or string (see bcd_digits format)
    "value_clamping":   {
        "enable": True,
        "max":    117.95,
        "min":    108.00,
    },
    "timing_ms":        {"max": 100.0, "min": 80.0},
    "ssm_function":     "SYSTEM_STATUS",  # ArincLabelBCD.SSMFunc member name
    "value_resolution": 0.01,
    "sdi_is_data":      False,
    "sdi":              0,
    "ssm":              "NORMAL_OPERATION",   # optional; defaults to NORMAL_OPERATION
    "data_init":        "",
    "pad_bits":         {},
}
```

- The `"ssm"` key is **optional** for BCD. When absent, `ssm_init` defaults to `ArincLabelBCD.SSM.NORMAL_OPERATION`.

### DISCRETE Specs Dictionary

```python
{
    "data_type":  "DISCRETE",
    "label":      270,
    "timing_ms":  {"max": 100.0, "min": 80.0},
    "sdi_is_data": False,
    "sdi":         0,
    "ssm":         "NORMAL_OPERATION",   # ArincLabelDISCRETE.SSM member name
    "data_init":   "",
    "pad_bits":    {
        "nose_gear_down":  {"bits": "11", "description": "Nose gear down and locked"},
        "flap_position":   {"bits": "18:14", "description": "Flap position code"},
    },
}
```

---

## 5. ArincLabelBase — Static Helper Functions

These functions are available as static methods on `ArincLabelBase` and can be called without any label object. They cover low-level packet manipulation, parsing, and bit utilities.

### 5.1 Packet Packing

#### `pack_oct`

```python
ArincLabelBase.pack_oct(label_octal: int, ssm: int, sdi: int, data: int) -> int
```

Packs an ARINC 429 32-bit word from field values. The label is provided in **octal** representation and is converted and bit-reversed internally. The parity bit (bit 31) is computed and set for odd parity.

| Parameter | Description |
|---|---|
| `label_octal` | Label number in octal integer representation (e.g. `203` for octal 203○) |
| `ssm` | SSM field value (`0`–`3`) |
| `sdi` | SDI field value (`0`–`3`) |
| `data` | Raw 19-bit data value (bits 10–28). Values wider than 19 bits are masked to `0x7FFFF`. |

Returns the complete 32-bit ARINC word including parity.

```python
word = ArincLabelBase.pack_oct(203, ssm=3, sdi=0, data=0x08750)
```

---

#### `pack_dec`

```python
ArincLabelBase.pack_dec(label_dec: int, ssm: int, sdi: int, data: int) -> int
```

Same as `pack_oct` but the label is provided in **decimal** (the raw decimal integer whose digit pattern is the desired octal, e.g. `203` to get label 203○). The label is bit-reversed as required by ARINC 429 wire order. **Parity is NOT computed** — the parity bit is left as `0`.

Use `pack_dec` when you need to construct a packet for internal manipulation and will compute parity separately, or when parity is irrelevant (e.g. building a mask).

```python
word = ArincLabelBase.pack_dec(203, ssm=3, sdi=0, data=0x08750)
```

---

#### `pack_dec_no_sdi_no_ssm`

```python
ArincLabelBase.pack_dec_no_sdi_no_ssm(label_dec: int, data: int) -> int
```

Packs a 32-bit word using a raw 24-bit data field occupying bits 8–31 (i.e., the SDI, data, and SSM fields are treated as a single contiguous 24-bit payload). Intended for protocol words defined by **ARINC 740** where the standard SDI/SSM field separation does not apply. Parity is computed and set.

| Parameter | Description |
|---|---|
| `label_dec` | Label in decimal representation (same convention as `pack_dec`) |
| `data` | 24-bit raw payload occupying bits 8–31 (`0x000000`–`0xFFFFFF`) |

```python
word = ArincLabelBase.pack_dec_no_sdi_no_ssm(label_dec=0, data=0xABCDEF)
```

---

### 5.2 Packet Unpacking

#### `unpack_oct`

```python
ArincLabelBase.unpack_oct(packet: int) -> tuple
```

Unpacks a 32-bit ARINC word into its constituent fields. The label ID bits are bit-reversed back to the natural octal order and returned as a Python octal string.

**Returns:** `(parity, ssm, data, sdi, oct_label_str)`

| Index | Field | Type | Description |
|---|---|---|---|
| `[0]` | `parity` | `int` | Parity bit value (`0` or `1`) |
| `[1]` | `ssm` | `int` | SSM field (`0`–`3`) |
| `[2]` | `data` | `int` | 19-bit data field value |
| `[3]` | `sdi` | `int` | SDI field (`0`–`3`) |
| `[4]` | `oct_label_str` | `str` | Label in Python octal notation, e.g. `'0o203'` |

```python
parity, ssm, data, sdi, label = ArincLabelBase.unpack_oct(word)
```

---

#### `unpack_dec`

```python
ArincLabelBase.unpack_dec(packet: int) -> tuple
```

Same as `unpack_oct` but returns the label ID as a **raw integer** directly from the packet ID field (bits 0–7), without bit-reversal. This raw value is the wire-order label byte (bit-reversed relative to the octal label number). To recover the original decimal label number, apply `_reverse_label_number()` to the returned value.

**Returns:** `(parity, ssm, data, sdi, raw_id_int)`

| Index | Field | Type | Description |
|---|---|---|---|
| `[0]` | `parity` | `int` | Parity bit value |
| `[1]` | `ssm` | `int` | SSM field |
| `[2]` | `data` | `int` | 19-bit data field value |
| `[3]` | `sdi` | `int` | SDI field |
| `[4]` | `raw_id_int` | `int` | Raw ID byte from the packet (wire order, bit-reversed) |

```python
parity, ssm, data, sdi, raw_id = ArincLabelBase.unpack_dec(word)
# Recover original decimal label:
original_label = ArincLabelBase._reverse_label_number(raw_id)
```

---

### 5.3 Data Initialization String Parser

#### `parse_data_init_str`

```python
ArincLabelBase.parse_data_init_str(data_init: str) -> int | float
```

Parses a data initialization string into a numeric value. This is the parser used by all label constructors for the `data_init` parameter.

| Input format | Example | Returned type | Returned value |
|---|---|---|---|
| Empty string | `""` | `int` | `0` |
| Hexadecimal | `"0xFF"` | `int` | `255` |
| Binary | `"0b1010"` | `int` | `10` |
| Decimal integer | `"255"` | `int` | `255` |
| Float | `"1.5"` | `float` | `1.5` |
| Scientific float | `"1.5e2"` | `float` | `150.0` |

Raises `ArincLabelBase.ValueInvalidException` if the string cannot be parsed in any of the above formats.

```python
ArincLabelBase.parse_data_init_str("0xFF")   # → 255  (int)
ArincLabelBase.parse_data_init_str("0b1100") # → 12   (int)
ArincLabelBase.parse_data_init_str("1.25")   # → 1.25 (float)
ArincLabelBase.parse_data_init_str("")       # → 0    (int)
```

> **Note on float `data_init` in DISCRETE labels:** The `ArincLabelDISCRETE` constructor explicitly rejects float initialization values and raises `ValueInvalidException` — discrete bits cannot be initialized from a floating-point representation.

---

### 5.4 Low-Level Utilities

#### `_validate_octal`

```python
ArincLabelBase._validate_octal(label_octal: int) -> bool
```

Validates that an integer represents a valid ARINC 429 label in octal notation — each decimal digit must be in the range `0`–`7`, and the value must be in the range `0`–`377`.

```python
ArincLabelBase._validate_octal(203)   # → True   (valid octal digits, in range)
ArincLabelBase._validate_octal(189)   # → False  (digit 8 and 9 are not octal)
ArincLabelBase._validate_octal(400)   # → False  (exceeds 377)
ArincLabelBase._validate_octal(0)     # → True
```

---

#### `_reverse_label_number`

```python
ArincLabelBase._reverse_label_number(label_number: int) -> int
```

Bit-reverses an 8-bit integer. Required because ARINC 429 transmits the label byte LSB first (bit 1 on the wire = bit 7 of the label code). The packed ID field therefore stores the bit-reversed label number relative to its natural octal representation.

```python
ArincLabelBase._reverse_label_number(0b10000011)  # → 0b11000001
```

---

#### `_octal_to_decimal`

```python
ArincLabelBase._octal_to_decimal(octal: int) -> int
```

Converts an octal integer representation (where digits are decimal digits `0`–`7`) to its true decimal value.

```python
ArincLabelBase._octal_to_decimal(10)   # → 8    (octal 10 = decimal 8)
ArincLabelBase._octal_to_decimal(377)  # → 255  (octal 377 = decimal 255)
ArincLabelBase._octal_to_decimal(203)  # → 131  (octal 203 = decimal 131)
```

---

#### `_parity`

```python
ArincLabelBase._parity(label_word: int) -> bool
```

Computes the parity bit value needed to achieve **odd parity** for a 32-bit word. Returns `True` if the parity bit should be set to `1` (i.e., the word without the parity bit has an even number of `1` bits), `False` otherwise.

Used internally by `pack_oct` and `pack_dec_no_sdi_no_ssm` to set bit 31.

```python
parity_bit = ArincLabelBase._parity(word_without_parity)
full_word = word_without_parity | (int(parity_bit) << 31)
```

---

## See Also

- [Equipment File Format](arinc-equipment-file-format) — JSON configuration reference for equipment files (`ArincEquip`, `ArincEquipFile`)
- [What is ARINC 429?](arinc-intro) — Physical layer, word structure, and data type encoding rules
- [Standard Labels Reference](arinc-standard-labels) — Standard label code assignments and parameter specifications
- [Logic file reference](logic-reference) — labels as logic files use them (`self.vars.<unit>.<label>`)
