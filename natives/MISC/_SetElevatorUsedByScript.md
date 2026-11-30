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
 "estimate_evidence": "143c1cbf0 -> 142c11970: inserts/flags the elevator id in the override map; scripts call (elevator, 1) on _FIND_ELEVATOR_AT_COORDS results next to 0xBB64 and (elevator, 0) on cleanup."
}
```
