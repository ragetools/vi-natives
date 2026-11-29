---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_SCRIPT_AREA_DISPLAY_HASH

```c
// 0x8D0C84EEE94B8C82
int _GET_SCRIPT_AREA_DISPLAY_HASH(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C19820",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_SCRIPT_AREA_DISPLAY_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (script area id) -> 142082f30: first non-zero of extension 0x1e +0x28, 0x92 +8, 0x95 +0xb4, 0x67 +8; scripts write it to a databinding int (f_15C) for the player's current area; the meaning of the value is unknown; bracket GET_OPEN_RATIO_OF_ELEVATOR_DOORS < x < _GET_SCRIPT_AREA_FROM_NAME_HASH"
}
```
