---
ns: OBJECT
confidence: rage.tools estimate low
---
## _SET_DOOR_TARGET_OPEN_RATIO

```c
// 0x74747C1F19CCFE39
void _SET_DOOR_TARGET_OPEN_RATIO(Any p0, float p1, BOOL p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x03CD6F20",
 "calls": 135,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "OBJECT::_SET_DOOR_TARGET_OPEN_RATIO",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: kept: 0x141ddf9a0 is the _SET_DOOR_OPEN_RATIO core with mode byte 4 instead of 2 and the door-object call 0x143ae9650 instead of 0x143ae64c0; lies between 0x3A20 (mode 6) and 0x63A4 (mode 3), both unnamed, all after SET_DOOR_OPEN_RATIO; what mode 4 means is still unknown"
}
```
