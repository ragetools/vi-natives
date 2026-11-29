---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_POOL_CUE_ANGLE

```c
// 0x412FBFBBAD843E28
void _SET_POOL_CUE_ANGLE(int p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E91120",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_POOL_CUE_ANGLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (pool table id, float) -> void: 143e95b90 stores the float at +0xbd0a4 of the table (143909390) when it changed; the pool script passes (angle % 360) - table heading in degrees, then 0x1447(table, 1); cue is a guess"
}
```
