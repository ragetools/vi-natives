---
ns: CLOCK
confidence: rage.tools exe-ghidra-medium
---
## _SET_ENCODED_DATE_TIME

```c
// 0x484E801B01B4B2DF
void _SET_ENCODED_DATE_TIME(Any* outTime, int second, int minute, int hour, int day, int month, int year);
```

## Parameters
* **outTime**:
* **second**:
* **minute**:
* **hour**:
* **day**:
* **month**:
* **year**:

## Research
```json
{
 "rva": "0x03CD70B0",
 "calls": 207,
 "arg_cells": 7,
 "return_cells": 0,
 "evidence": "builds a date (day, month, year) and time (hour, minute, second) and writes seconds since base year 1970 (0x7b2) to the ref; scripts pass GET_CLOCK_SECONDS..GET_CLOCK_YEAR then read _GET_HOURS_FROM_SECONDS of the result.",
 "estimate": "CLOCK::_SET_ENCODED_DATE_TIME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: behaviour matched to its family: 0x14208d9f0 builds a date (day, month, year = args 5..7; hour, minute, second = 4, 3, 2) and writes FUN_145351dc0(date, 1970), the seconds-since-base-year encoder of _GET_SECONDS_SINCE_BASE_YEAR (0xED1B) and _ADD_TO_SECONDS_SINCE_BASE_YEAR (0x7888); the family noun cannot be used because the name must sort between SET_DOOR_* (0x63A4) and SET_ENTITY_"
}
```
