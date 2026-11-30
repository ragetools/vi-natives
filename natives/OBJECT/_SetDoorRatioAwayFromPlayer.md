---
ns: OBJECT
aliases: ["_SET_DOOR_TARGET_OPEN_RATIO"]
confidence: rage.tools estimate low
---
## _SET_DOOR_RATIO_AWAY_FROM_PLAYER

```c
// 0x74747C1F19CCFE39
void _SET_DOOR_RATIO_AWAY_FROM_PLAYER(Any p0, float p1, BOOL p2, int p3);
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
 "estimate": "OBJECT::_SET_DOOR_RATIO_AWAY_FROM_PLAYER",
 "estimate_confidence": "low",
 "estimate_evidence": "_SET_DOOR_OPEN_RATIO core with mode byte 4, no position, door object vfunc +0xa8 computes the side; script door helper case 2, coord twin is 0x3A20 (mode 6). Which side it opens to is a guess."
}
```
