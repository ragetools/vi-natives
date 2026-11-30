---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_ELEVATOR_LOCKED

```c
// 0xC40C9383829F8F61
void _SET_ELEVATOR_LOCKED(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C1A670",
 "calls": 13,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_ELEVATOR_LOCKED",
 "estimate_confidence": "low",
 "estimate_evidence": "143c1cc90 -> 142c11970: writes the bool into the elevator's script override record (same record as 0x634D/0x82A2/0xBB64); called with 1 after an item interaction in one mission. LOCKED is a guess."
}
```
