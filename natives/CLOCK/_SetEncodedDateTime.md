---
ns: CLOCK
confidence: rage.tools estimate low
---
## _SET_ENCODED_DATE_TIME

```c
// 0x484E801B01B4B2DF
void _SET_ENCODED_DATE_TIME(Any* p0, int p1, int p2, int p3, int p4, int p5, int p6);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:

## Research
```json
{
 "rva": "0x03CD70B0",
 "calls": 207,
 "arg_cells": 7,
 "return_cells": 0,
 "estimate": "CLOCK::_SET_ENCODED_DATE_TIME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: behaviour matched to its family: 0x14208d9f0 builds a date (day, month, year = args 5..7; hour, minute, second = 4, 3, 2) and writes FUN_145351dc0(date, 1970), the seconds-since-base-year encoder of _GET_SECONDS_SINCE_BASE_YEAR (0xED1B) and _ADD_TO_SECONDS_SINCE_BASE_YEAR (0x7888); the family noun cannot be used because the name must sort between SET_DOOR_* (0x63A4) and SET_ENTITY_"
}
```
