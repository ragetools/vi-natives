---
ns: OBJECT
aliases: ["_SET_DOOR_TARGET_RATIO"]
confidence: rage.tools estimate low
---
## _SET_DOOR_RATIO_TOWARDS_PLAYER

```c
// 0x63A4C87D28A78ABD
void _SET_DOOR_RATIO_TOWARDS_PLAYER(Any p0, float p1, BOOL p2, int p3);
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
 "estimate": "OBJECT::_SET_DOOR_RATIO_TOWARDS_PLAYER",
 "estimate_confidence": "low",
 "estimate_evidence": "_SET_DOOR_OPEN_RATIO core with mode byte 3, no position, door object vfunc +0xb0 (twin of 0x7474's +0xa8); script door helper case 1, coord twin is 0x5FAD (mode 5). Side is a guess."
}
```
