---
ns: PLAYER
confidence: rage.tools estimate low
---
## _TRY_GET_LOCATION_ATTRIBUTE

```c
// 0xC6396759E4A85D45
BOOL _TRY_GET_LOCATION_ATTRIBUTE(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04509AD0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PLAYER::_TRY_GET_LOCATION_ATTRIBUTE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id, key, int* out) -> bool via FUN_14450e5b0: DAT_149e25720 store, FUN_145ec2f10 lookup, binary search of a 0x20-stride table by key then of an 8-stride table by id, writes the int at +4; scripts pass key 0xCED85689 and test out <= 1"
}
```
