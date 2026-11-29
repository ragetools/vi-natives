---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_POSITIONED_LIGHT_MIN_YAW

```c
// 0xDCB62106D19F9F6E
void _SET_POSITIONED_LIGHT_MIN_YAW(int p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04508810",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_POSITIONED_LIGHT_MIN_YAW",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (index, float rad) -> FUN_14450fde0: record +0x74 = value*57.2958, +0x81 = 1; always set together with 0x83F2"
}
```
