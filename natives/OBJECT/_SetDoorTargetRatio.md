---
ns: OBJECT
confidence: rage.tools estimate low
---
## _SET_DOOR_TARGET_RATIO

```c
// 0x63A4C87D28A78ABD
void _SET_DOOR_TARGET_RATIO(Any p0, float p1, BOOL p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x03CD6F80",
 "calls": 82,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "OBJECT::_SET_DOOR_TARGET_RATIO",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_142c17fc0: same ratio clamp and target +0xEE/+0xF0, mode 3, int +0x101, no position, FUN_143ae9580 (vfunc +0xb0 on the door); scripts pass -1, 0 or 1 with (1, 0 or 2); sorts after 0x7474 (mode 4)"
}
```
