---
ns: PLAYER
confidence: rage.tools estimate low
---
## _IS_INTERACTION_READY

```c
// 0x127634E91716C1A1
BOOL _IS_INTERACTION_READY(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04502FA0",
 "calls": 30,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PLAYER::_IS_INTERACTION_READY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (interaction handle, bool) -> bool: FUN_1420f4a70 -> FUN_145071430(obj,1,1,flag): true when FUN_144f9fed0 passes, state +0x78 == 1 (or the bool is false), +0x84 == 1 and the user object +0x1F0 has +0xBD8 == 0 and the right +0xC0 bits; scripts test it after BF30 (interaction valid); between 0x3960 and BF30"
}
```
