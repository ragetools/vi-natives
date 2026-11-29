---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_ELEVATOR_USED_BY_SCRIPT

```c
// 0x82A28379F1D6C35F
void _SET_ELEVATOR_USED_BY_SCRIPT(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C1A710",
 "calls": 8,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_ELEVATOR_USED_BY_SCRIPT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (elevator, bool): 143c1cbf0 -> 142c11970 inserts/flags the elevator id in map DAT_149eddd68/70 beside the elevator definitions; scripts call it on _FIND_ELEVATOR_AT_COORDS results next to 0xBB64 (elevator script control estimate) with the same bool; meaning of the map not traced; bracket SET_AREA_DATA_INT..SET_SCRIPT_AREA_COORDS (after the SET_ELEVATOR_ estimates)"
}
```
