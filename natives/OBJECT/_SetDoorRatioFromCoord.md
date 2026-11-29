---
ns: OBJECT
confidence: rage.tools estimate low
---
## _SET_DOOR_RATIO_FROM_COORD

```c
// 0x3A20BEF482A4EB87
void _SET_DOOR_RATIO_FROM_COORD(Any p0, float p1, BOOL p2, Vector3 p3, int p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x03CD6EB0",
 "calls": 13,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "OBJECT::_SET_DOOR_RATIO_FROM_COORD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_142c181f0: clamps the ratio to [-1,1], writes target +0xEE/+0xF0, mode +0x100 = 6, bool +0x101, Vector3 +0xF4..+0xFC, then FUN_140688910 on the door component; the script helper uses it when only the second position is given (player coords) and 0x5FAD for the first; sorts after _SET_DOOR_OPEN_RATIO (mode 2)"
}
```
